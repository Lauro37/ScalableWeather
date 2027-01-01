from pathlib import Path
import numpy as np
import xarray as xr
import shutil
from climate_pipeline.visualisation import difference

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

def yearly_mean(ds:xr.Dataset):
    """
    calculate the yearly mean of each variable for each locational grid cell in the dataset ds.
    Every year is processed seperately and saved in separate zarr files to protect from runtime failures.
    At the end one merged files is created.
    """
    years = np.unique(ds.time.dt.year.values)
    year_stores=[]
    for y in years:
        print(f"Processing year {y}")
        final_store = DATA_DIR / f"era5_annual_{int(y)}.zarr"
        tmp_store = DATA_DIR / f".tmp_era5_annual_{int(y)}.zarr"
        year_stores.append(final_store)
        if final_store.exists():
            year_stores.append(final_store)
            print(f"Already exists: {y}")
            continue

        # Remove incomplete temporary output
        if tmp_store.exists():
            shutil.rmtree(tmp_store)
        
        yr_mean=(ds.sel(time=f"{int(y)}")).mean(dim="time",skipna=True).expand_dims(year=[int(y)]).chunk({
        "year": 1,
        "latitude": 4,
        "longitude": 4
    })

        yr_mean.to_zarr(tmp_store, mode="w")
        tmp_store.rename(final_store)

    merged = xr.open_mfdataset(
        [str(p) for p in year_stores],
        engine="zarr",
        combine="by_coords",
        consolidated=False,
    )
    merged.to_zarr("./era5_t2m_tp_yearly.zarr", mode="w")

def yearly_mean_national(ds_means:xr.Dataset)->xr.Dataset:
    """
    input: the dataset obtained by yearly_mean (so means already calculated per year but locally, so take mean over lat and lon)
    """
    be_yearly=ds_means.mean(dim=["latitude","longitude"])
    return(be_yearly)

def yearly_mean_nosave(ds:xr.Dataset):
    """Method used for benchmarking processing time, no write time."""
    years = np.unique(ds.time.dt.year.values)

    for y in years:

        yr_mean=(ds.sel(time=f"{int(y)}")).mean(dim="time",skipna=True).expand_dims(year=[int(y)])
        yr_mean.compute()
    return None
    
def basin_anomaly(da: xr.DataArray,baseline: slice,
    spatial_dims: tuple[str, str] = ("latitude", "longitude"),
) -> xr.DataArray:
    """Compute spatial mean minus baseline-period climatology mean."""
    climatology = da.sel(time=baseline).mean(dim="time")
    anomaly = da - climatology
    return anomaly.mean(dim=spatial_dims)

def hourly_tp_to_daily_mm(
    tp_hourly: xr.DataArray,   
    time_dim: str = "time",
) -> xr.DataArray:
    daily_mm = tp_hourly.resample({time_dim: "1D"}).sum(dim=time_dim,skipna=True,min_count=24) * 1000.0
    daily_mm.attrs["units"] = "mm/day"
    return daily_mm

def to_daily_mm_2(ds):
    #check if faster
    daily = ds.coarsen(time=24, boundary="exact").sum(skipna=True)
    daily = ds.assign_coords(time=daily.time.dt.floor("D"))
    
def max_consecutive_dry_days(
    precip: xr.DataArray | xr.Dataset,
    threshold_mm: float = 1.0,
    dim: str = "time",
) -> xr.DataArray:
    if isinstance(precip, xr.Dataset):
        precip = precip["tp"]

    is_dry = (precip < threshold_mm).astype(int)
    if is_dry.chunks is not None:
        is_dry = is_dry.chunk({dim: -1})

    def _max_run(arr: np.ndarray) -> float:
        best = 0
        run = 0
        for val in arr:
            if val:
                run += 1
                if run > best:
                    best = run
            else:
                run = 0
        return float(best)

    return xr.apply_ufunc(
        _max_run,
        is_dry,
        input_core_dims=[[dim]],
        vectorize=True,
        dask="parallelized",
        output_dtypes=[float],
    )

def interannual_analysis(ds:xr.Dataset,y1:int,y2:int,var:str,tol: float = 0.0,vis=True):
    """Shows difference between two years. Input: dataset containing the value to be compared ie mean year temperature."""
    delta = ds[var].sel(year=y2) - ds[var].sel(year=y1)
    vals = delta.stack(cell=("latitude", "longitude")).dropna(dim="cell").values.astype(float)
    n = vals.size
    if n == 0:
        raise ValueError(f"No valid cells for {var} between {y1} and {y2}")

    inc = vals[vals > tol]
    dec = vals[vals < -tol]
    if (vis):
        plot=difference(delta,y1,y2,var)
    return {
        "n_cells": float(n),
        "pct_increased": 100.0 * inc.size / n,
        "pct_decreased": 100.0 * dec.size / n,
        "pct_unchanged": 100.0 * (n - inc.size - dec.size) / n,
        "median_increase": float(np.median(inc)) if inc.size else np.nan,
        "median_decrease": float(np.median(dec)) if dec.size else np.nan,
        "p90_delta": float(np.percentile(inc, 90)) if inc.size else np.nan,
        "p10_delta": float(np.percentile(dec, 10)) if dec.size else np.nan,
    }, plot