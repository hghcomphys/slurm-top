from stop import job
from stop.job import JobMetrics
from stop.node import NodeMetrics
from stop.partition import PartitionMetrics
from stop.plot import plot
from stop.user import UserMetrics


def main():

    node_metrics = NodeMetrics.collect()
    partition_metrics = PartitionMetrics.collect()
    user_metrics = UserMetrics.collect()
    plot(metrics=(node_metrics, partition_metrics, user_metrics))


if __name__ == "__main__":
    main()
