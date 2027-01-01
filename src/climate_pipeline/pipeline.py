import cdsapi
from climate_pipeline.fetch import fetch_arco
from climate_pipeline.processing import select_country
def run_pipeline(country:str,timeslice,geo:bool=True):
    if (geo):
        ds=fetch_arco("https://arco.datastores.ecmwf.int/cadl-arco-geo-002/arco/reanalysis_era5_single_levels/sfc/geoChunked.zarr")
    else: 
        ds="https://arco.datastores.ecmwf.int/cadl-arco-time-002/arco/reanalysis_era5_single_levels/sfc/timeChunked.zarr"
    ds_country=select_country(ds,country)
    return(ds_country.sel(time=timeslice)) 