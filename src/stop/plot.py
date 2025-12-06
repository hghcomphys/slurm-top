from typing import Tuple
import plotext as plt


def plot(metrics: Tuple) -> None:

    node_metrics, partition_metrics = metrics

    plt.clt()
    plt.cld()
    plt.theme("matrix")

    node_len = max(len(n.name) for n in node_metrics)

    plt.simple_stacked_bar(
        [
            f"{node.name:<{node_len}}"
            f" ( "
            f"{node.state:<8}"
            f"|{node.cpu_alloc:4}/{node.cpu_total:<4}"
            f"|{node.gpu_alloc:4}/{node.gpu_total:<4}"
            f"|{int(node.mem_alloc/1024):4}/{int(node.mem_total/1024):<4}"
            ")"
            for node in node_metrics
        ],
        [
            [33.33 * node.cpu_alloc / node.cpu_total for node in node_metrics],
            [33.33 * node.gpu_alloc / node.gpu_total for node in node_metrics],
            [33.33 * node.mem_alloc / node.mem_total for node in node_metrics],
        ],
        width=100,
        title="Node State and CPU/GPU/MEM Allocation",
        # labels=["CPU", "GPU", "MEM"],
    )
    plt.show()
    print(
        f"{'Total':>{node_len}}"
        " ( "
        f"{' ':<8}"
        f"|{sum(node.cpu_alloc for node in node_metrics):4}/{sum(node.cpu_total for node in node_metrics):<4}"
        f"|{sum(node.gpu_alloc for node in node_metrics):4}/{sum(node.gpu_total for node in node_metrics):<4}"
        f"|{sum(node.mem_alloc/1024 for node in node_metrics):4.0f}/{sum(node.mem_total/1024 for node in node_metrics):<4.0f}"
        ")"
    )

    partition_len = max(len(p.name) for p in partition_metrics)
    plt.simple_stacked_bar(
        [
            f"{partition.name:<{partition_len}}"
            " ( "
            f"{partition.running_jobs:<3}"
            f"| {partition.queued_jobs:<3}"
            f"| {partition.failed_jobs:<3}"
            f"| {partition.completed_jobs:<2}"
            " )"
            for partition in partition_metrics
        ],
        [
            [parition.running_jobs for parition in partition_metrics],
            [parition.queued_jobs for parition in partition_metrics],
            [parition.failed_jobs for parition in partition_metrics],
            [parition.completed_jobs for parition in partition_metrics],
        ],
        width=60,
        title="Partition Running/Queued/Failed/Completed Jobs",
        # labels=["Running", "Queued", "Failed", "Completed"],
    )
    plt.show()
    print(
        f"{'Total':>{partition_len}}"
        " ( "
        f"{sum(p.running_jobs for p in partition_metrics):<3}"
        f"| {sum(p.queued_jobs for p in partition_metrics):<3}"
        f"| {sum(p.failed_jobs for p in partition_metrics):<3}"
        f"| {sum(p.completed_jobs for p in partition_metrics):<2}"
        " )"
    )
