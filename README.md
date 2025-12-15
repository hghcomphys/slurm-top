# SLURM top 

SLURM-top, in short `stop`, is a basic Python command-line tool for viewing the status of a SLURM cluster.
It provides a dashboard showing nodes, jobs, users, partitions, and overall cluster utilization.


<!-- ## **Features** -->
<!---->
<!-- * Real-time SLURM cluster overview -->
<!-- * Monitor nodes, jobs, users, partitions, and load -->
<!-- * Fast and clean terminal interface -->
<!-- * Configurable refresh interval and output style -->
<!-- * Optional `.slurmtoprc` config file for customization -->

## Requirements

* SLURM commands must be available in `PATH` (`sinfo`, `squeue`, etc.)


## Installation

```bash
pip install --user git+https://github.com/hghcomphys/slurm-top.git
```

To uninstall, run
```
pip uninstall slurm-top
```

## Example

```bash
stop
```

<img src="docs/images/stop.png" alt="demo screemshot" width="700"/>


<!-- ## **Commands** -->
<!---->
<!-- | Command            | Description                              | -->
<!-- | ------------------ | ---------------------------------------- | -->
<!-- | `slurm-top top`    | Show live SLURM cluster status dashboard | -->
<!-- | `slurm-top --help` | Show usage and available options         | -->
<!---->


## License

MIT License.
See `LICENSE` for details.

