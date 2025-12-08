from typing import List, Tuple

import plotext as plt

from stop.node import NodeMetrics
from stop.partition import PartitionMetrics
from stop.user import UserMetrics


def plot(metrics: Tuple) -> None:
    plt.clt()
    plt.cld()
    # plt.theme("matrix")
    node_metrics, partition_metrics, user_metrics = metrics
    plot_node(metrics=node_metrics)
    plot_partition(metrics=partition_metrics, filter_unused_partitions=True)
    plot_user(metrics=user_metrics, nodes=node_metrics)


def plot_user(
    metrics: Tuple[UserMetrics, ...],
    nodes: Tuple[NodeMetrics, ...],
) -> None:
    labels = [
        f"{user.name:<10}"
        f" ( "
        f"cpu: {user.cpu_alloc:<4}"
        f" | mem: {user.mem_alloc:<4}"
        ")"
        for user in metrics
    ]
    total_cpu = sum_all("cpu_total", nodes)
    total_mem = sum_all("mem_total", nodes) // 1024
    values = [
        [50.0 * user.cpu_alloc / total_cpu for user in metrics],
        [50.0 * user.mem_alloc / total_mem for user in metrics],
    ]
    plt.simple_stacked_bar(
        labels,
        values,
        width=100,
        title="User CPU/MEM Allocation",
        # labels=["CPU", "MEM"],
    )
    plt.show()
    print()
    # print(
    #     f"{'Total':<10}"
    #     f" ( "
    #     f"{sum_all('cpu_alloc', metrics):<4}/{total_cpu:<4}"
    #     f" | mem: {sum_all('mem_alloc', metrics):<4}/{total_mem:<4}"
    #     ")"
    # )


def plot_node(
    metrics: Tuple[NodeMetrics, ...],
    filter_unused_nodes: bool = False,
) -> None:
    node_name_len = max(len(n.name) for n in metrics)
    node_state_len = max(len(n.state) for n in metrics)
    labels = [
        f"{node.name:<{node_name_len}}"
        f" ( "
        f"{node.state:<{node_state_len}} "
        f"|{node.cpu_alloc:4}/{node.cpu_total:<4}"
        f"|{node.gpu_alloc:4}/{node.gpu_total:<4}"
        f"|{node.mem_alloc//1024:4}"
        f"/{node.mem_total//1024:<4}"
        ")"
        for node in metrics
    ]
    values = [
        [33.33 * node.cpu_alloc / node.cpu_total for node in metrics],
        [33.33 * node.gpu_alloc / node.gpu_total for node in metrics],
        [33.33 * node.mem_alloc / node.mem_total for node in metrics],
    ]
    if filter_unused_nodes:
        labels, values = filter_zeros(labels, values)
    plt.simple_stacked_bar(
        labels,
        values,
        width=100,
        title="Node State and CPU/GPU/MEM Allocation",
        # labels=["CPU", "GPU", "MEM"],
    )
    plt.show()
    print(
        f"{'Total':>{node_name_len}}"
        " ( "
        f"{' ':<{node_state_len}} "
        f"|{sum_all('cpu_alloc', metrics):4}"
        f"/{sum_all('cpu_total', metrics):<4}"
        f"|{sum_all('gpu_alloc', metrics):4}"
        f"/{sum_all('gpu_total', metrics):<4}"
        f"|{sum_all('mem_alloc', metrics)//1024:4}"
        f"/{sum_all('mem_total', metrics)//1024:<4}"
        ")"
    )
    print()


def plot_partition(
    metrics: Tuple[PartitionMetrics, ...],
    filter_unused_partitions: bool = False,
) -> None:
    partition_len = max(len(p.name) for p in metrics)
    labels = [
        f"{partition.name:<{partition_len}}"
        " ( "
        f"{partition.running_jobs:<3}"
        f"| {partition.queued_jobs:<3}"
        f"| {partition.failed_jobs:<3}"
        f"| {partition.completed_jobs:<2}"
        " )"
        for partition in metrics
    ]
    values = [
        [parition.running_jobs for parition in metrics],
        [parition.queued_jobs for parition in metrics],
        [parition.failed_jobs for parition in metrics],
        [parition.completed_jobs for parition in metrics],
    ]
    if filter_unused_partitions:
        labels, values = filter_zeros(labels, values)
    plt.simple_stacked_bar(
        labels,
        values,
        width=70,
        title="Partition Running/Queued/Failed/Completed Jobs",
        # labels=["Running", "Queued", "Failed", "Completed"],
    )
    plt.show()
    print(
        f"{'Total':>{partition_len}}"
        " ( "
        f"{sum_all('running_jobs', metrics):<3}"
        f"| {sum_all('queued_jobs', metrics):<3}"
        f"| {sum_all('failed_jobs', metrics):<3}"
        f"| {sum_all('completed_jobs', metrics):<3}"
        " )"
    )
    print()


def sum_all(
    metric_name: str,
    metrics: Tuple,
) -> int:
    return sum(getattr(m, metric_name) for m in metrics)


def filter_zeros(labels: List[str], values: List[List[float]]) -> Tuple:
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
