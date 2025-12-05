from typing import Tuple
import plotext as plt


def plot(metrics: Tuple) -> None:

    node_metrics, partition_metrics = metrics

    plt.clt()
    plt.cld()
    plt.theme("matrix")

    plt.simple_stacked_bar(
        [
            f"{node.name}" f" ( {node.state:8}"
            # "["
            f"|{node.cpu_alloc:3}/{node.cpu_total:<3}"
            f"|{node.gpu_alloc:2}/{node.gpu_total:<2}"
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

    plt.simple_stacked_bar(
        [
            f"{partition.name:<15}" " ( "
            # "["
            f"{partition.running_jobs}"
            f"/{partition.queued_jobs}"
            f"/{partition.failed_jobs}"
            f"/{partition.completed_jobs}"
            " )"
            for partition in partition_metrics
        ],
        [
            [parition.running_jobs for parition in partition_metrics],
            [parition.queued_jobs for parition in partition_metrics],
            [parition.failed_jobs for parition in partition_metrics],
            [parition.completed_jobs for parition in partition_metrics],
        ],
        width=100,
        title="Jobs Running/Queued/Failed/Completed Staus per Partition",
        # labels=["Running", "Queued", "Failed", "Completed"],
    )
    plt.show()
    print(
        f"{'All jobs':>15}"
        " ( "
        f"{sum(p.running_jobs for p in partition_metrics)}"
        f"/{sum(p.queued_jobs for p in partition_metrics)}"
        f"/{sum(p.failed_jobs for p in partition_metrics)}"
        f"/{sum(p.completed_jobs for p in partition_metrics)}"
        " )"
    )
