from stop.node import NodeMetrics
from stop.partition import PartitionMetrics
from stop.plot import TUIDashboard
from stop.slurm import SlurmAPI
from stop.user import UserMetrics


def main():
    slurm = SlurmAPI()
    node_metrics = NodeMetrics.collect(slurm)
    partition_metrics = PartitionMetrics.collect(slurm)
    user_metrics = UserMetrics.collect(slurm)
    TUIDashboard.plot(metrics=(node_metrics, partition_metrics, user_metrics))


if __name__ == "__main__":
    main()
