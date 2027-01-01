
import xarray as xr
from pathlib import Path
import os
from dotenv import load_dotenv, find_dotenv
#access .env
env_path = find_dotenv(usecwd=True)
print("Loaded .env:", env_path or "NOT FOUND")
load_dotenv()

#requesting data using the CDS API is very time consuming, as the request enters a queue and might be stuck there for a while
#this is not ideal when we want to process a lot of data in batches to save diskspace 
#so instead accessing the arco data stores, 
#see https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=analysis_ready_data for more info
token = os.environ.get("DATA_API_TOKEN", "").strip()
if not token:
    raise RuntimeError("DATA_API_TOKEN is not set")

def fetch_arco(url:str)->xr.Dataset:
    """
    Access the zarr store at url and return as an xarray dataset.
    """
    ds = xr.open_zarr(
    url,
    consolidated=True,
    storage_options={
        "headers": {"Authorization": f"Bearer {token}"}
    },
     chunks={}
    )
    return(ds)

#Example code for using the API 
#example input:
#dataset = 'reanalysis-era5-pressure-levels'
#request = {
#  'product_type': ['reanalysis'],
#  'variable': ['geopotential'],
#  'year': ['2024'],
#  'month': ['03'],
#  'day': ['01'],
#  'time': ['13:00'],
#  'pressure_level': ['1000'],
#  'data_format': 'netcdf',
#}
# target="download.nc"
#PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Data directory
#DATA_DIR = PROJECT_ROOT / "data"

#create data directory if it doesn't exist:
#DATA_DIR.mkdir(parents=True, exist_ok=True)

#target = 'data/download.nc'
#def fetch_batch(client,dataset,request,filename):
#    target = DATA_DIR / filename
#    client.retrieve(dataset, request, str(target))
#    return(xr.open_dataset(str(target), engine="netcdf4"))


