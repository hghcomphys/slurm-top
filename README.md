# SLURM top 

SLURM-top, in short `stop`, is a simple Python command-line tool for viewing the status of a SLURM cluster.
<!-- It provides a dashboard showing nodes, jobs, users, partitions, and overall cluster utilization. -->


<!-- ## **Features** -->
<!---->
<!-- * Real-time SLURM cluster overview -->
<!-- * Monitor nodes, jobs, users, partitions, and load -->
<!-- * Fast and clean terminal interface -->
<!-- * Configurable refresh interval and output style -->
<!-- * Optional `.slurmtoprc` config file for customization -->


## Installation

```bash
pip install --user git+https://github.com/hghcomphys/slurm-top.git
```

To uninstall, run
```
pip uninstall slurm-top
```

## Usage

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

## Requirements

* SLURM command-line tools available in `PATH` (`sinfo`, `squeue`, etc.)


## License

MIT License.
See `LICENSE` for details.

