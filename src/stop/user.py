from dataclasses import dataclass
from typing import Tuple

from stop.job import JOB_STATE_RUNNING, JobMetrics
from stop.slurm import SlurmAPI


@dataclass(frozen=True)
class UserMetrics:
    name: str
    cpu_alloc: int
    mem_alloc: int
    gpu_alloc: int
    num_jobs: int
    billing: int

    @classmethod
    def collect(cls, slurm: SlurmAPI):
        jobs = JobMetrics.collect(slurm)
        users_name = sorted(set(job.user for job in jobs))
        users_cpu = {user: 0 for user in users_name}
        users_mem = {user: 0 for user in users_name}
        users_job = {user: 0 for user in users_name}
        users_gpu = {user: 0 for user in users_name}
        users_cost = {user: 0 for user in users_name}
        for job in jobs:
            if not job.state == JOB_STATE_RUNNING:
                continue
            mem_alloc_per_job, cpu_alloc_per_job, gpu_alloc_per_job, billing_per_job = (
                cls.get_user_allocations(slurm, job.job_id)
            )
            users_job[job.user] += 1
            users_mem[job.user] += mem_alloc_per_job
            users_cpu[job.user] += cpu_alloc_per_job
            users_gpu[job.user] += gpu_alloc_per_job
            users_cost[job.user] += billing_per_job
        users = []
        for user in users_name:
            users.append(
                UserMetrics(
                    name=user,
                    cpu_alloc=users_cpu[user],
                    mem_alloc=users_mem[user],
                    gpu_alloc=users_gpu[user],
                    num_jobs=users_job[user],
                    billing=users_cost[user],
                )
            )
        return tuple(users)

    @classmethod
    def get_user_allocations(
        cls,
        slurm: SlurmAPI,
        job_id: str,
    ) -> Tuple[int, ...]:

        response = slurm.scontrol(args=("show", "job", job_id))
        mem_alloc, cpu_alloc, gpu_alloc, billing = 0, 0, 0, 0
        for line in response:
            if "TRES=":
                splits = line.split(",")
                if "mem=" in line:
                    mem_alloc = int(splits[1].split("=")[-1][:-1])
                if "cpu=" in line:
                    cpu_alloc = int(splits[0].split("=")[-1])
                if "gres/gpu=" in line:
                    gpu_alloc = int(splits[-1].split("=")[-1])
                if "billing=" in line:
                    billing = int(splits[3].split("=")[-1])
        return mem_alloc, cpu_alloc, gpu_alloc, billing
