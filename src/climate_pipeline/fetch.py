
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
def fetch_batch(client,dataset,request,filename):
    target = DATA_DIR / filename
    client.retrieve(dataset, request, str(target))
    return(xr.open_dataset(str(target), engine="netcdf4"))