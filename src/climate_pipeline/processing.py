import regionmask
import numpy as np
import xarray as xr
def select_country(ds:xr.Dataset,countryname:str):
    '''
    Selects the grid cells corresponding to a given country from the ERA5 surface dataset.
    Input: 
    ds: xarray dataset containing longitudinal and latitudinal data
    countryname: name of the country to be selected
    '''
    countries = regionmask.defined_regions.natural_earth_v5_0_0.countries_110
    country_id = countries.map_keys(countryname)

    mask = countries.mask(ds["longitude"], ds["latitude"])
    country_mask = mask == country_id

    if not bool(country_mask.any()):
        raise ValueError(
            f"No grid points selected for '{countryname}'. "
            "Grid resolution may be too coarse for this country."
        )
    valid_lat = country_mask.any(dim="longitude")
    valid_lon = country_mask.any(dim="latitude")

    lat_idx = np.flatnonzero(valid_lat.values)
    lon_idx = np.flatnonzero(valid_lon.values)

    lat_slice = slice(int(lat_idx.min()), int(lat_idx.max()) + 1)
    lon_slice = slice(int(lon_idx.min()), int(lon_idx.max()) + 1)
    ds_country = ds.isel( #removes all longitudes and latitudes outside of a box grid, avoids too many NaN values
        latitude=lat_slice, longitude=lon_slice)
    mask_country_subset = country_mask.isel(latitude=lat_slice, longitude=lon_slice)
    ds_country=ds_country.where(mask_country_subset)
    ds_country["in_country"] = mask_country_subset
    return(ds_country)

def nans_per_pixel(ds:xr.Dataset,var:str):
    """Looks at dataset containing a regional mask to decide whether there are any NaN values for given variable."""
    ds_var = ds[var]
    mask = ds["in_country"]

    in_country_nan = ds_var.where(mask).isnull()
    nan_rate_by_pixel = (in_country_nan.sum(dim="time") / ds_var.sizes["time"]).compute()

    always_nan = (nan_rate_by_pixel == 1.0) & mask.compute()
    sometimes_nan = (nan_rate_by_pixel > 0) & (nan_rate_by_pixel < 1.0)

    print("Always-NaN pixels inside mask:", int(always_nan.sum()))
    print("Sometimes-NaN pixels inside mask:", int(sometimes_nan.sum()))
    print(nan_rate_by_pixel.where(mask.compute()).to_dataframe(name="nan_rate").dropna().sort_values("nan_rate", ascending=False).head(15))