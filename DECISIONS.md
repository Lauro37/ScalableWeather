# Technical decisions
## 1 Accessing the data
**Status:** Accepted
### Context
The project requires processing ERA5 climate data over a geographical region covering Belgium, with the objective of calculating annual mean values for each grid cell. The data can not be stored locally on the device.
### Decision
ARCO (analyis ready cloud optimized) zarr data stores.
### Rationale
allows acces to data without having to download or request. most efficient and scalable, so this approach was chosen for this specific project. Zarr is optimal for accessing multidimensional scientific data and integrates with Python tools such as Dask and xarray. Potential downside is that not all data is available this way. 

### Alternatives considered:
There are various methods of accessing the dataset:
- Downloading from the website: downloading and storing the complete dataset locally would introduce unnecessary storage and data transfer requirements. 
- Using the API to request data: all recent data is available, but requests can spend minutes or even hours in the queue, not very scalable or fast.

## 2 Selection of ERA5 ARCO Zarr Store Chunking Strategy
**Status:** Proposed
### Context:
THe ARCO Zarr stores offer both time-chunked and geo-chunked options. Performance of the data-analysis depends on this chunking strategy. Primary objective is to calculate annual mean values for every spatial grid cell covering Belgium.

### Decision
Select the time-chunked ARCO Zarr store as the initial data source.

### Rationale:
The primary computational operation involves temporal aggregation across multiple observations for each spatial grid cell. Time-oriented chunking therefore appears to be a suitable initial choice for this workload.

### Alternatives considered:
- Geo-chunked store: Potentially better suited for workflows that primarily retrieve or process geographically defined regions. Since mean is calculated per chunk this potentially is also a good choice

### Future evaluation:
Benchmark both store configurations using the same geographical and temporal subset. Reconsider if geo-chunking provides better performance, evaluated using
- total processing time
- memory usage
- data access time

