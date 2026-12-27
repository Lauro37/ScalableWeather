import hvplot.xarray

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
    return(plot)
