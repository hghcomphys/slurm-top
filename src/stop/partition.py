from __future__ import annotations
from typing import Tuple, Literal
import subprocess
from dataclasses import dataclass


@dataclass(frozen=True)
class PartitionMetrics:
    name: str
    running_jobs: int
    queued_jobs: int
    failed_jobs: int
    completed_jobs: int


def get_parition_status(
    query: Literal["running", "pending", "failed", "completed"],
    partitions=Tuple[str, ...],
) -> Tuple[int, ...]:
    query_results = subprocess.Popen(
        [
            "squeue",
            "--noheader",
            "--states",
            f"{query}",
            "--format",
            "%30P",
        ],
        stdout=subprocess.PIPE,
    )
    status = {p: 0 for p in partitions}
    for line in query_results.stdout:
        line = line.lstrip().rstrip().decode("utf-8")
        status[line] += 1
    return tuple(status.values())


def collect_parition_metrics() -> Tuple[PartitionMetrics]:

    partition_query = subprocess.Popen(
        [
            "sinfo",
            "--noheader",
            "--Format",
            "partitionname:30",
        ],
        stdout=subprocess.PIPE,
    )
    partitions = tuple(line.rstrip().decode("utf-8") for line in partition_query.stdout)
    running_jobs = get_parition_status("running", partitions)
    queued_jobs = get_parition_status("pending", partitions)
    failed_jobs = get_parition_status("failed", partitions)
    completed_jobs = get_parition_status("completed", partitions)

    return tuple(
        PartitionMetrics(name, running, queued, failed, completed)
        for name, running, queued, failed, completed in zip(
            partitions,
            running_jobs,
            queued_jobs,
            failed_jobs,
            completed_jobs,
        )
    )
