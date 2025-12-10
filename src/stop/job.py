from __future__ import annotations

from dataclasses import dataclass
from typing import Tuple

from stop.slurm import SlurmAPI

JOB_STATE_RUNNING = "RUNNING"


@dataclass(frozen=True)
class JobMetrics:
    job_id: str
    state: str
    user: str
    account: str
    mem_alloc: str
    cpu_alloc: str
    tres_alloc: str

    @classmethod
    def collect(cls, slurm: SlurmAPI) -> Tuple[JobMetrics, ...]:

        jobs = []
        response = slurm.squeue(
            args=(
                "--noheader",
                "--format",
                "%.8u %.12a %.12i %.10T %.10m %.10C %.10b",
            )
        )
        for line in response:
            user, account, job_id, state, memory, cpu, tres = line.split()
            jobs.append(
                JobMetrics(
                    job_id=job_id,
                    state=state,
                    user=user,
                    account=account,
                    mem_alloc=memory,
                    cpu_alloc=cpu,
                    tres_alloc=tres,
                )
            )
        return tuple(jobs)
