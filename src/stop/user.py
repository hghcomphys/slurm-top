from dataclasses import dataclass
from gc import freeze

from stop.job import JobMetrics


@dataclass(frozen=True)
class UserMetrics:
    name: str
    cpu_alloc: int
    mem_alloc: int
    tres_alloc: str

    @classmethod
    def collect(cls):
        jobs = JobMetrics.collect()
        users_name = sorted(set(job.user for job in jobs))
        users_cpu = {user: 0 for user in users_name}
        users_mem = {user: 0 for user in users_name}
        users_tres = {user: "" for user in users_name}
        for job in jobs:
            users_cpu[job.user] += int(job.cpu_alloc)
            users_mem[job.user] += int(job.mem_alloc[:-1])
            if job.tres_alloc.startswith("gpu"):
                users_tres[job.user] = ", ".join(
                    [
                        item
                        for item in (
                            users_tres[job.user],
                            job.tres_alloc,
                        )
                        if item
                    ]
                )

        users = []
        for user in users_name:
            users.append(
                UserMetrics(
                    name=user,
                    cpu_alloc=users_cpu[user],
                    mem_alloc=users_mem[user],
                    tres_alloc=users_tres[user],
                )
            )
        return tuple(users)
