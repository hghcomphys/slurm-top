from typing import List, Tuple

import plotext as plt

from stop.node import UNAVAILABLE_NODE_STATES, NodeMetrics
from stop.partition import PartitionMetrics
from stop.user import UserMetrics


class TUIDashboard:

    @classmethod
    def plot(cls, metrics: Tuple) -> None:
        plt.clt()
        plt.cld()
        # plt.theme("matrix")
        node_metrics, partition_metrics, user_metrics = metrics
        cls.plot_nodes(metrics=node_metrics)
        cls.plot_partitions(metrics=partition_metrics, filter_unused_partitions=True)
        cls.plot_users(metrics=user_metrics, nodes=node_metrics, top_users=20)
        print()

    @classmethod
    def plot_users(
        cls,
        metrics: Tuple[UserMetrics, ...],
        nodes: Tuple[NodeMetrics, ...],
        top_users: int = -1,
    ) -> None:
        labels = [
            f"{user.name:<10}"
            f" ( "
            f"bill: {user.billing:<3}"
            f" | job: {user.num_jobs:<3}"
            f" | {user.mem_alloc:<4}"
            f" | {user.cpu_alloc:<4}"
            f" | {user.gpu_alloc:<4}"
            ")"
            for user in metrics
        ]
        total_mem = cls._sum_all("mem_total", nodes) // 1024
        total_cpu = cls._sum_all("cpu_total", nodes)
        total_gpu = cls._sum_all("gpu_total", nodes)
        values = [
            [33.33 * user.mem_alloc / total_mem for user in metrics],
            [33.33 * user.cpu_alloc / total_cpu for user in metrics],
            [33.33 * user.gpu_alloc / total_gpu for user in metrics],
        ]
        if top_users > 0:
            labels, values = cls._filter_least_used(labels, values, top_users)
        plt.simple_stacked_bar(
            labels,
            values,
            width=100,
            title=f"SLURM Top {top_users if top_users > 0 else ''} Users MEM/CPU/GPU Allocations",
            # labels=["MEM", "CPU", "GPU"],
            # marker="|",
        )
        plt.show()

    @classmethod
    def plot_nodes(
        cls,
        metrics: Tuple[NodeMetrics, ...],
        filter_unused_nodes: bool = False,
    ) -> None:
        node_name_len = max(len(n.name) for n in metrics)
        node_state_len = max(len(n.state) for n in metrics)
        labels = [
            f"{node.name:<{node_name_len}}"
            f" ( "
            f"{node.state:<{node_state_len}} "
            f"|{node.mem_alloc//1024:5}"
            f"/{node.mem_total//1024:<5}"
            f"|{node.cpu_alloc:4}"
            f"/{node.cpu_total:<4}"
            f"|{node.gpu_alloc:4}"
            f"/{node.gpu_total:<4}"
            ")"
            for node in metrics
        ]
        values = [
            [33.33 * node.mem_alloc / node.mem_total for node in metrics],
            [33.33 * node.cpu_alloc / node.cpu_total for node in metrics],
            [33.33 * node.gpu_alloc / node.gpu_total for node in metrics],
        ]
        if filter_unused_nodes:
            labels, values = cls._filter_unused(labels, values)
        plt.simple_stacked_bar(
            labels,
            values,
            width=100,
            title="SLURM Node State and MEM/CPU/GPU Allocations",
            # labels=["MEM", "CPU", "GPU"],
            # marker="|",
        )
        plt.show()
        available_nodes = len(
            [
                node.state
                for node in metrics
                if node.state.upper() not in UNAVAILABLE_NODE_STATES
            ]
        )
        available_nodes_ratio = f"{available_nodes}/{len(metrics)}"
        print(
            f"{'Total':>{node_name_len}}"
            " ( "
            f"{available_nodes_ratio:<{node_name_len-3}}"
            f"|{cls._sum_all('mem_alloc', metrics)//1024:5}"
            f"/{cls._sum_all('mem_total', metrics)//1024:<5}"
            f"|{cls._sum_all('cpu_alloc', metrics):4}"
            f"/{cls._sum_all('cpu_total', metrics):<4}"
            f"|{cls._sum_all('gpu_alloc', metrics):4}"
            f"/{cls._sum_all('gpu_total', metrics):<4}"
            ")"
        )

    @classmethod
    def plot_partitions(
        cls,
        metrics: Tuple[PartitionMetrics, ...],
        filter_unused_partitions: bool = False,
    ) -> None:
        partition_len = max(len(p.name) for p in metrics)
        labels = [
            f"{partition.name:<{partition_len}}"
            " ( "
            f"user: {len(partition.users):<4}"
            f"| {partition.running_jobs:<3}"
            f"| {partition.queued_jobs:<3}"
            f"| {partition.failed_jobs:<3}"
            f"| {partition.suspended_jobs:<3}"
            f"| {partition.completed_jobs:<3}"
            " )"
            for partition in metrics
        ]
        values = [
            [partition.running_jobs for partition in metrics],
            [partition.queued_jobs for partition in metrics],
            [partition.failed_jobs for partition in metrics],
            [partition.suspended_jobs for partition in metrics],
            [partition.completed_jobs for partition in metrics],
        ]
        if filter_unused_partitions:
            labels, values = cls._filter_unused(labels, values)
        plt.simple_stacked_bar(
            labels,
            values,
            width=100,
            title="SLURM Partition Running/Queued/Failed/Suspended/Completed Jobs",
            # labels=["Running", "Queued", "Failed", "Suspended", "Completed"],
            # marker="|",
        )
        plt.show()
        all_users = set()
        [all_users.update(p.users) for p in metrics]
        print(
            f"{'Total':>{partition_len}}"
            " ( "
            f"user: {len(all_users):<4}"
            f"| {cls._sum_all('running_jobs', metrics):<3}"
            f"| {cls._sum_all('queued_jobs', metrics):<3}"
            f"| {cls._sum_all('failed_jobs', metrics):<3}"
            f"| {cls._sum_all('suspended_jobs', metrics):<3}"
            f"| {cls._sum_all('completed_jobs', metrics):<3}"
            " )"
        )

    @classmethod
    def _sum_all(
        cls,
        metric_name: str,
        metrics: Tuple,
    ) -> int:
        return sum(getattr(m, metric_name) for m in metrics)

    @classmethod
    def _filter_unused(
        cls,
        labels: List[str],
        values: List[List[float]],
    ) -> Tuple:
        usage = {label: 0.0 for label in labels}
        for values_per_stack in values:
            for label, value in zip(labels, values_per_stack):
                usage[label] += value
        filtered_labels = [label for label in usage if usage[label] > 0]
        filtered_values = [
            [value for value, label in zip(values_per_stack, usage) if usage[label] > 0]
            for values_per_stack in values
        ]
        return filtered_labels, filtered_values

    @classmethod
    def _filter_least_used(
        cls,
        labels: List[str],
        values: List[List[float]],
        keep_top: int,
    ) -> Tuple:
        usage = {label: 0.0 for label in labels}
        for values_per_stack in values:
            for label, value in zip(labels, values_per_stack):
                usage[label] += value
        try:
            threshold = sorted([v for v in usage.values()], reverse=True)[keep_top]
        except IndexError:
            threshold = 0
        filtered_labels = [label for label in usage if usage[label] > threshold]
        filtered_values = [
            [
                value
                for value, label in zip(values_per_stack, usage)
                if usage[label] > threshold
            ]
            for values_per_stack in values
        ]
        return filtered_labels, filtered_values
