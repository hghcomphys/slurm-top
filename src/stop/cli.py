from stop.node import collect_node_metrics
from stop.plot import plot


def main():

    node_metrics = collect_node_metrics()
    plot(node_metrics)


if __name__ == "__main__":
    main()
