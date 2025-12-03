import subprocess
from typing import Tuple
from dataclasses import dataclass


@dataclass(frozen=True)
class NodeMetrics:
    name: str
    state: str
    cpu_alloc: int
    cpu_total: int
    mem_alloc: int
    mem_total: int
    gpu_alloc: int
    gpu_total: int
    users: Tuple[str]


def collect_node_metrics() -> Tuple[NodeMetrics]:
    """Collects metrics from each SLURM node."""

    nodes = []
    node_info = subprocess.Popen(
        [
            "sinfo",
            "--noheader",
            "--Format",
            "nodelist:15,statelong:12"
            ",cpusstate:.14,allocmem:.10,memory:.10"
            ",gresused:.25,gres:.25",
            "--Node",
        ],
        stdout=subprocess.PIPE,
    )
    for line in node_info.stdout:
        line = line.rstrip().decode("utf-8")

        name, state, cpu, mem_alloc, mem_total, gres_used, gres_total = line.split()
        cpu_alloc, _, _, cpu_total = cpu.split("/")
        gres_used_parts = gres_used.split(",")
        gres_total_parts = gres_total.split(",")

        gpu_alloc = 0
        for gres_used_part in gres_used_parts:
            if gres_used_part.startswith("gpu:"):
                gpu_parts = (
                    gres_used_part.replace("(", ":").replace(")", ":").split(":")
                )
                for gpu_part in gpu_parts:
                    if gpu_part.isdigit():
                        gpu_alloc += int(gpu_part)
                        break

        gpu_total = 0
        for gres_total_part in gres_total_parts:
            if gres_total_part.startswith("gpu:"):
                gpu_parts = (
                    gres_total_part.replace("(", ":").replace(")", ":").split(":")
                )
                for gpu_part in gpu_parts:
                    if gpu_part.isdigit():
                        gpu_total += int(gpu_part)
                        break

        skip = False
        for node in nodes:
            if node.name == name:
                skip = True
        if skip:
            continue

        users = set()
        user_cpus = subprocess.Popen(
            [
                "squeue",
                "--noheader",
                "--states",
                "running",
                "--format",
                "%.10u",
                "--nodelist",
                name,
            ],
            stdout=subprocess.PIPE,
        )
        for line in user_cpus.stdout:
            line = line.rstrip().decode("utf-8")
            user = line.split()[0]
            users.add(user)

        nodes.append(
            NodeMetrics(
                name=name,
                state=state,
                cpu_alloc=int(cpu_alloc),
                cpu_total=int(cpu_total),
                mem_alloc=int(mem_alloc),
                mem_total=int(mem_total),
                gpu_alloc=gpu_alloc,
                gpu_total=gpu_total,
                users=tuple(users),
            )
        )
    return tuple(nodes)
