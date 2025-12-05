from stop.node import collect_node_metrics
from stop.partition import collect_parition_metrics
from stop.plot import plot


def main():

    node_metrics = collect_node_metrics()
    partition_metrics = collect_parition_metrics()
    plot(metrics=(node_metrics, partition_metrics))


if __name__ == "__main__":
    main()
