# Data Access

This project accesses a subset of the ERA5 single-levels reanalysis dataset through the Analysis-Ready, Cloud-Optimized (ARCO) Zarr data store.

## Scope & Format

- **Included subset:** Surface dataset only (the ARCO store also provides wave data, which is out of scope).
- **Primary layout:** Time-chunked Zarr store.
- **Publication & cadence:** First published on `14/06/2018` and continuously updated.
- **License:** [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Authentication & Setup

1. Request and configure an API key following the instructions on the [Copernicus Climate Data Store (CDS) API guide](https://cds.climate.copernicus.eu/how-to-api).
2. Review variable coverage, temporal bounds, and terms in the [ERA5 single-levels data overview](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=overview).

## Notes for Contributors

- Keep credentials out of version control (use environment variables or a local `.cdsapirc` file excluded by `.gitignore`).
- Because the upstream dataset is continuously updated, pin date ranges or snapshot identifiers in experiment configs when reproducibility is required.