
import xarray as xr
from pathlib import Path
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
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Data directory
DATA_DIR = PROJECT_ROOT / "data"

#create data directory if it doesn't exist:
DATA_DIR.mkdir(parents=True, exist_ok=True)

#target = 'data/download.nc'
#def fetch_batch(client,dataset,request,filename):
#    target = DATA_DIR / filename
#    client.retrieve(dataset, request, str(target))
#    return(xr.open_dataset(str(target), engine="netcdf4"))



#requesting data using the CDS API is very time consuming, as the request enters a queue and might be stuck there for a while
#this is not ideal when we wwant to process a lot of data in batches to save diskspace 
#so i am switching over to ARCO zarr stores.

def fetch_arco(url):
    ds = xr.open_zarr(
    url,
    consolidated=True,
    storage_options={
        "headers": {"Authorization": f"Bearer 263b98b9-64f5-4211-815b-d8162c2d88bc"}
    },
     chunks={}
    )
    return(ds)

def fetch_batch(url):
    return(fetch_arco(url))
