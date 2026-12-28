import hvplot.xarray
import matplotlib.pyplot as plt
import regionmask
import numpy as np 
import holoviews as hv
def plot_yearly_avg(ds):
    da = ds["t2m"].copy()

    da.data = da.data - 273.15

    da.attrs["units"] = "°C"
    da.attrs["long_name"] = "Annual mean 2m temperature"
    plot = da.hvplot.quadmesh(
        x="longitude",
        y="latitude",
        groupby="year",
        cmap="coolwarm",
        clim=(5,13),  # lock color scale so years stay comparable
        clabel="Temperature (°C)",
        frame_width=500,
        frame_height=400,
        colorbar=True,
    )
    regions = regionmask.defined_regions.natural_earth_v5_0_0.countries_110
    gdf = regions.to_geodataframe()

    belgium_gdf = gdf[
        gdf.apply(lambda r: "Belgium" in str(r.values) or r.name == "Belgium", axis=1)
    ][["geometry"]].set_crs("EPSG:4326", allow_override=True)

    polygon = belgium_gdf.geometry.iloc[0]
    coords = np.array(polygon.exterior.coords)

    boundary = hv.Path(
        [(coords[:, 0], coords[:, 1])],
        kdims=["longitude", "latitude"]
    ).opts(
        color="black",
        line_width=2
    )
    return(plot * boundary)
def plot_national_temp(ds):
    plt.plot(ds["year"],ds["t2m"]- 273.15) #-273.15 converts Kelvin to Celsius
    plt.ylabel("National mean temperature (°C)")
    plt.xlabel("Year")