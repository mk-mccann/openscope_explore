import marimo

__generated_with = "0.23.16"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import pandas as pd
    import scipy as sp
    import xarray as xr
    import polars
    import matplotlib.pyplot as plt
 
    from pathlib import Path

    from dandi import dandiapi, download
    from pynwb import NWBHDF5IO

    return NWBHDF5IO, Path, mo, np, pd, plt


@app.cell
def _(Path):
    data_dir: Path = Path("/run/media/matt/mccann_ssd/openscope")
    files = sorted(list(data_dir.glob("*.nwb")))
    return (files,)


@app.cell
def _(files):
    files
    return


@app.cell
def _(NWBHDF5IO, files):
    # optogenetics & stim and pupil file - let's take a peek
    with NWBHDF5IO(files[0], "r") as _f:
        _ogen_file = _f.read()

    _ogen_file
    return


@app.cell
def _(NWBHDF5IO, files, np, pd):
    # Actually read the data from the file
    with NWBHDF5IO(files[0], "r") as _f:
        _ogen_file = _f.read()

        # Get raw running wheel data to visualize
        run_rot: np.ndarray = _ogen_file.acquisition['raw_running_wheel_rotation'].data[:1000]
        run_sig_volt: np.ndarray = _ogen_file.acquisition['running_wheel_signal_voltage'].data[:1000]
        run_supp_volt: np.ndarray = _ogen_file.acquisition['running_wheel_supply_voltage'].data[:1000]

        # Get raw eye tracking data to visualize
        pupil_1: np.ndarray = _ogen_file.acquisition['EyeTracking']['pupil_tracking'].data[:1000]
        # eye1_pupil: np.ndarray = _ogen_file.acquisition['eye_tracking_pupil_diameter'].data[:1000]

        # Get processed data from the file
        optotagging: np.ndarray = _ogen_file.processing['optotagging']['optotagging'].data[:1000]
        optotagging_stim: pd.DataFrame = _ogen_file.processing['optotagging']['optogenetic_stimulation'].to_dataframe()
        running_speed: np.ndarray = _ogen_file.processing['running']['running_speed'].data[:1000]
        stimulus = _ogen_file.processing['stimulus']['timestamps'].data[:1000]

        electrodes: pd.DataFrame = _ogen_file.electrodes.to_dataframe() 

        print(_ogen_file.intervals.keys())
        stim_name = "init_grating_presentations"
        stim_table: pd.DataFrame = _ogen_file.intervals[stim_name].to_dataframe()
    return (stim_table,)


@app.cell
def _(stim_table: "pd.DataFrame"):
    stim_table.head()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Visualize a subset of probe data
    """)
    return


@app.cell
def _(NWBHDF5IO, files, np):
    # probes - read with the '.data' attribute to get the data as a numpy array
    with NWBHDF5IO(files[1], "r") as _f:
        probe_file = _f.read()
        lfp: np.ndarray = probe_file.acquisition['probe_0_lfp_data'].data[:,150]  # first 100 samples, first 3 channels
    return (lfp,)


@app.cell
def _(lfp: "np.ndarray", plt):
    plt.plot(lfp[int(.6e7):int(0.65e7)])  # Plot the first channel of LFP data
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
