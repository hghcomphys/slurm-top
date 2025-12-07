from stop.node import NodeMetrics
from stop.partition import PartitionMetrics
from stop.plot import plot


def main():

    node_metrics = NodeMetrics.collect()
    partition_metrics = PartitionMetrics.collect()
    plot(metrics=(node_metrics, partition_metrics))


if __name__ == "__main__":
    main()
