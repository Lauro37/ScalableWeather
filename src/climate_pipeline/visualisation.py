import hvplot.xarray
import matplotlib.pyplot as plt
import regionmask
import numpy as np 
import holoviews as hv
def plot_yearly_avg(ds,variable:dict,country:str):
    '''
    plots yearly mean temperature per grid cell on an interactive widget, 
    where the year can be selected using a slider and the mean temperature is plotted on a map.

    Input: 
    ds: xarray with a value to be plotted per year for each cell in a grid
    variable: dictionary with three keys: varname the variable name as it appears in the dataset
    unit: unit to be displayed on the graph
    country: string of country name
    '''
    da = ds[variable["varname"]].copy()

    da.data = da.data - 273.15
    

    minimum =da.min().compute().item()
    maximum = da.max().compute().item()

    
    plot = da.hvplot.quadmesh(
        x="longitude",
        y="latitude",
        groupby="year",
        cmap="coolwarm",
        clim=(minimum,maximum),  # lock color scale so years stay comparable
        clabel=variable["unit"],
        tiles="OSM",
        alpha=0.65,
        frame_width=500,
        frame_height=400,
        colorbar=True,
    )
    
    return(plot )
def plot_national_mean(ds,var:dict):
    plt.plot(ds["year"],ds[var["varname"]]- 273.15) #-273.15 converts Kelvin to Celsius
    plt.ylabel(var['label'])
    plt.xlabel("Year")

def difference(delta,y1,y2,var):
    vmax = max(abs(float((delta).max().compute())),abs(float((delta).min().compute())))
    
    plot = delta.hvplot.quadmesh(
        x="longitude",
        y="latitude",
        cmap="coolwarm",
        clim=(-vmax, vmax),
        tiles="OSM", 
        alpha=0.65,        
        frame_width=500,
        frame_height=400,
        title=f"Δ {var} ({y2} − {y1})",
    )
    return(plot)