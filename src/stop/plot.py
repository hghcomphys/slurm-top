from typing import Tuple

import plotext as plt

from stop.node import NodeMetrics


def plot(metrics: Tuple[NodeMetrics]) -> None:

    node_names = [node.name for node in metrics]

    # plt.clt()
    plt.cld()
    plt.theme("matrix")
    # plt.subplots(2, 1)

    # # plt.subplot(1, 1)
    # plt.simple_bar(
    #     node_names,
    #     [node.cpu_alloc / node.cpu_total for node in metrics],
    #     # [node.gpu_alloc / node.gpu_total for node in metrics],
    #     width=100,
    #     title="SLURM Allocated CPUs per Node",
    # )

    # # plt.subplot(2, 1)
    plt.simple_stacked_bar(
        node_names,
        [
            [0.3333 * node.cpu_alloc / node.cpu_total for node in metrics],
            [0.3333 * node.gpu_alloc / node.gpu_total for node in metrics],
            [0.3333 * node.mem_alloc / node.mem_total for node in metrics],
        ],
        width=100,
        title="SLURM Allocated Recources per Node",
        labels=["CPU", "GPU", "MEM"],
    )

    # matrix = [[1, 2], [3, 4]]
    # plt.heatmap(matrix)

    plt.show()
