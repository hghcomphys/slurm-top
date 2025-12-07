"""
Originally written by Guy Driesen (2023).
Modified by Hossein Ghorabnfekr (2025).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Tuple

from stop.slurm import SlurmAPI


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

    @classmethod
    def collect(cls) -> Tuple[NodeMetrics, ...]:

        nodes = []
        response = SlurmAPI.sinfo(
            args=(
                "--noheader",
                "--Format",
                "nodelist:15,statelong:12"
                ",cpusstate:.14,allocmem:.10,memory:.10"
                ",gresused:.25,gres:.25",
                "--Node",
            ),
        )
        for line in response:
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
                )
            )
        return tuple(nodes)

    @classmethod
    def sum_all_nodes(
        cls,
        node_metric_name: str,
        metrics: Tuple[NodeMetrics, ...],
    ) -> int:
        return sum(getattr(m, node_metric_name) for m in metrics)
