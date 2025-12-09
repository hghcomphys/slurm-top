from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Dict, Literal, Tuple

from stop.slurm import SlurmAPI


@dataclass(frozen=True)
class PartitionMetrics:
    name: str
    running_jobs: int
    queued_jobs: int
    failed_jobs: int
    completed_jobs: int
    users: Tuple[str, ...]

    @classmethod
    def get_partitions(cls) -> Tuple[str, ...]:
        response = SlurmAPI.sinfo(
            args=(
                "--noheader",
                "--Format",
                "partitionname:30",
            ),
        )
        return tuple(response)

    @classmethod
    def get_jobs_status(
        cls,
        query: Literal["running", "pending", "failed", "completed"],
        partitions: Tuple[str, ...],
    ) -> Tuple[int, ...]:
        response = SlurmAPI.squeue(
            args=(
                "--noheader",
                "--states",
                f"{query}",
                "--format",
                "%30P",
            )
        )
        status = {p: 0 for p in partitions}
        for line in response:
            status[line] += 1
        return tuple(status.values())

    @classmethod
    def get_users(cls) -> Dict:
        users = defaultdict(set)
        response = SlurmAPI.squeue(args=("-h", "-o", "%30P %20u"))
        for line in response:
            partition, user = line.split()
            users[partition].add(user)
        return users

    @classmethod
    def collect(cls) -> Tuple[PartitionMetrics, ...]:

        partitions = cls.get_partitions()
        running_jobs = cls.get_jobs_status("running", partitions)
        queued_jobs = cls.get_jobs_status("pending", partitions)
        failed_jobs = cls.get_jobs_status("failed", partitions)
        completed_jobs = cls.get_jobs_status("completed", partitions)
        users_per_partition = cls.get_users()

        return tuple(
            PartitionMetrics(
                name,
                running,
                queued,
                failed,
                completed,
                tuple(users_per_partition[user]),
            )
            for name, running, queued, failed, completed, user in zip(
                partitions,
                running_jobs,
                queued_jobs,
                failed_jobs,
                completed_jobs,
                users_per_partition,
            )
        )
