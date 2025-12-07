import subprocess
from typing import Tuple


class SlurmAPI:

    @classmethod
    def run(cls, cmd: str, args: Tuple[str, ...]) -> Tuple[str, ...]:
        response = subprocess.Popen(
            [cmd, *args],
            stdout=subprocess.PIPE,
        )
        if response.stdout is not None:
            return tuple(line.rstrip().decode("utf-8") for line in response.stdout)
        else:
            raise ValueError("Slurm responses None")

    @classmethod
    def sinfo(cls, args: Tuple[str, ...]) -> Tuple[str, ...]:
        return cls.run("sinfo", args)

    @classmethod
    def squeue(cls, args: Tuple[str, ...]) -> Tuple[str, ...]:
        return cls.run("squeue", args)
