from pathlib import Path
import numpy as np
import xarray as xr
import shutil
out_dir = Path("./data")
#processing by year to maintain checkpoints, and only those that failed need to be rerun. 
def yearly_mean(ds):
    years = np.unique(ds.time.dt.year.values)
    year_stores=[]
    for y in years:
        print(f"Processing year {y}")
        final_store = out_dir / f"era5_annual_{int(y)}.zarr"
        tmp_store = out_dir / f".tmp_era5_annual_{int(y)}.zarr"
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
def yearly_mean_BE(ds_means):
    #only works if all days are available for all grids
    be_yearly=ds_means.mean(dim=["latitude","longitude"])
    return(be_yearly)

def yearly_mean_nosave(ds):
    years = np.unique(ds.time.dt.year.values)
    year_stores=[]
    for y in years:
        print(f"Processing")
        yr_mean=(ds.sel(time=f"{int(y)}")).mean(dim="time",skipna=True).expand_dims(year=[int(y)]).chunk({
        "year": 1,
        "latitude": 4,
        "longitude": 4
    })
    tmp_store = out_dir / f".tmp_benchmark.zarr"
    yr_mean.to_zarr(tmp_store, mode="w")
