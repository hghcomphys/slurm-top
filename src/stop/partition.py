from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Dict, Literal, Tuple

from stop.slurm import SlurmAPI

JOB_STATUS_QUERY = Literal[
    "RUNNING",
    "PENDING",
    "FAILED",
    "COMPLETED",
    "SUSPENDED",
]


@dataclass(frozen=True)
class PartitionMetrics:
    name: str
    running_jobs: int
    queued_jobs: int
    failed_jobs: int
    completed_jobs: int
    suspended_jobs: int
    users: Tuple[str, ...]

    @classmethod
    def collect(cls, slurm: SlurmAPI) -> Tuple[PartitionMetrics, ...]:

        partitions = cls.get_partitions(slurm)
        running_jobs = cls.get_jobs_status(slurm, "RUNNING", partitions)
        queued_jobs = cls.get_jobs_status(slurm, "PENDING", partitions)
        failed_jobs = cls.get_jobs_status(slurm, "FAILED", partitions)
        completed_jobs = cls.get_jobs_status(slurm, "COMPLETED", partitions)
        suspended_jobs = cls.get_jobs_status(slurm, "SUSPENDED", partitions)
        users_per_partition = cls.get_users(slurm)

        return tuple(
            PartitionMetrics(
                name,
                running,
                queued,
                failed,
                completed,
                suspended,
                tuple(users_per_partition[name]),
            )
            for name, running, queued, failed, completed, suspended in zip(
                partitions,
                running_jobs,
                queued_jobs,
                failed_jobs,
                completed_jobs,
                suspended_jobs,
            )
        )

    @classmethod
    def get_partitions(cls, slurm: SlurmAPI) -> Tuple[str, ...]:
        response = slurm.sinfo(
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
        slurm: SlurmAPI,
        query: JOB_STATUS_QUERY,
        partitions: Tuple[str, ...],
    ) -> Tuple[int, ...]:
        response = slurm.squeue(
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
    def get_users(cls, slurm: SlurmAPI) -> Dict:
        users = defaultdict(set)
        response = slurm.squeue(args=("-h", "-o", "%30P %20u"))
        for line in response:
            partition, user = line.split()
            users[partition].add(user)
        return users
