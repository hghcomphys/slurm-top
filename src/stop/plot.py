from typing import Tuple

import plotext as plt

from stop.node import NodeMetrics


def plot(metrics: Tuple[NodeMetrics]) -> None:

    plt.clt()
    plt.cld()
    plt.theme("pro")
    # plt.subplots(2, 1)

    # plt.subplot(1, 1)
    # plt.bar(
    #     node_names,
    #     [node.cpu_alloc / node.cpu_total for node in metrics],
    #     # [node.gpu_alloc / node.gpu_total for node in metrics],
    #     width=2/5,
    #     orientation="h",
    # )
    # plt.title("SLURM Allocated CPUs per Node")

    # plt.simple_bar(
    #     node_names,
    #     [node.cpu_alloc / node.cpu_total for node in metrics],
    #     # [node.gpu_alloc / node.gpu_total for node in metrics],
    #     width=100,
    #     title="SLURM Allocated CPUs per Node",
    # )

    # # plt.subplot(2, 1)
    plt.simple_stacked_bar(
        [
            f"{node.name}"
            f" ( {node.state:8}"
            # "["
            f"|{node.cpu_alloc:3}/{node.cpu_total:<3}"
            f"|{node.gpu_alloc:2}/{node.gpu_total:<2}"
            f"|{int(node.mem_alloc/1024):4}/{int(node.mem_total/1024):<4}"
            ")"
            for node in metrics
        ],
        [
            [33.33 * node.cpu_alloc / node.cpu_total for node in metrics],
            [33.33 * node.gpu_alloc / node.gpu_total for node in metrics],
            [33.33 * node.mem_alloc / node.mem_total for node in metrics],
        ],
        width=200,
        title="SLURM Node State and Resource Allocation per Node (%)",
        labels=["CPU", "GPU", "MEM"],
    )

    # matrix = [[1, 2], [3, 4]]
    # plt.heatmap(matrix)

    # plt.show()

    # plt.clt()
    # plt.cld()
    # plt.theme("pro")
    # plt.simple_stacked_bar(
    #     node_names,
    #     [
    #         [33.33 * node.cpu_alloc / node.cpu_total for node in metrics],
    #         [33.33 * node.gpu_alloc / node.gpu_total for node in metrics],
    #         [33.33 * node.mem_alloc / node.mem_total for node in metrics],
    #     ],
    #     width=100,
    #     title="SLURM Allocated Recources per Node (%)",
    #     labels=["CPU", "GPU", "MEM"],
    # )
    # plt.simple_bar(
    #     [node.name for node in metrics],
    #     [len(node.users) for node in metrics],
    #     # [node.cpu_alloc / node.cpu_total for node in metrics],
    #     # [node.gpu_alloc / node.gpu_total for node in metrics],
    #     width=100,
    #     # title="SLURM Allocated CPUs per Node",
    # )
    # print("YES")

    plt.show()
