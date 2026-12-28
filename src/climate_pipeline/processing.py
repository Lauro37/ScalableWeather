import regionmask
import numpy as np
def select_country(ds,countryname:str):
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

     #selecting only those grid squares within the country
    return(ds_country.where(mask_country_subset),country_mask)
    