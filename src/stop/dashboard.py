from typing import Tuple

from textual.app import App
from textual.widgets import DataTable


class MetricsApp(App):

    def __init__(self, metrics: Tuple) -> None:
        super().__init__()
        node_metrics, partition_metrics, user_metrics = metrics
        self.node_metrics = node_metrics
        self.partition_metrics = partition_metrics
        self.user_metrics = user_metrics

    def compose(self):
        self.node_table = DataTable()
        self.node_table.add_columns(
            "Node",
            "State",
            "Memory (GB)",
            "CPU",
            "GPU",
        )
        yield self.node_table
        self.partition_table = DataTable()
        self.partition_table.add_columns(
            "Partition",
            "Running",
            "Queued",
            "Failed",
            "Suspended",
            "Completed",
            "Users",
        )
        yield self.partition_table
        self.user_table = DataTable()
        self.user_table.add_columns(
            "Name",
            "Billing",
            "Jobs",
            "Memory",
            "CPU",
            "GPU",
        )
        yield self.user_table

    def on_mount(self):
        # self.theme = "nord"
        self.node_table.add_rows(
            [
                (
                    node.name,
                    node.state,
                    f"{node.mem_alloc//1024}/{node.mem_total//1024}",
                    f"{node.cpu_alloc}/{node.cpu_total}",
                    f"{node.gpu_alloc}/{node.gpu_total}",
                )
                for node in self.node_metrics
            ]
        )
        self.partition_table.add_rows(
            [
                (
                    partition.name,
                    partition.running_jobs,
                    partition.queued_jobs,
                    partition.failed_jobs,
                    partition.suspended_jobs,
                    partition.completed_jobs,
                    len(partition.users),
                )
                for partition in self.partition_metrics
            ]
        )
        self.user_table.add_rows(
            [
                (
                    user.name,
                    user.billing,
                    user.num_jobs,
                    self._sum_all("mem_alloc", self.user_metrics),
                    self._sum_all("cpu_alloc", self.user_metrics),
                    self._sum_all("gpu_alloc", self.user_metrics),
                )
                for user in self.user_metrics
            ]

        )

    @classmethod
    def _sum_all(
        cls,
        metric_name: str,
        metrics: Tuple,
    ) -> int:
        return sum(getattr(m, metric_name) for m in metrics)


class Dashboard:

    @classmethod
    def show(cls, metrics: Tuple) -> None:
        app = MetricsApp(metrics)
        app.run()
