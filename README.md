# A Large-Scale Climate Pipeline in Belgium

An end-to-end Python pipeline for accessing, processing, and visualising large-scale ERA5 reanalysis data to study long-term temperature and precipitation patterns across Belgium.

## Research Questions

How can large-scale ERA5 climate data be efficiently accessed, processed, and visualised to analyse long-term temperature patterns across Belgium?

- **Mean annual temperature per grid cell:** Compute the mean yearly temperature for each available ERA5 grid cell covering Belgium.
- **Country-wide yearly evolution:** Track Belgium's yearly average temperature over time.
- **Inter-annual local differences:** Compare two target years to evaluate:
  - Which areas are warmer or rainier.
  - The magnitude of differences across grid cells.
  - Spatial and temporal anomaly detection.

## Data Access

See [access.md](access.md) for details on the ARCO Zarr surface subset, licensing (`CC-BY 4.0`), and Copernicus CDS API authentication.

## Repository Structure

- `access.md`  Data source scope, licensing, and authentication notes.
- `README.md`  Project overview and research questions.
- `DECISIONS.ms` Explanation of technical decisions made.
- `src/`  Zarr ingestion, Belgium spatial masking, aggregation, and anomaly modules.
- `notebooks/` or `scripts/` Pipeline entry points and visualisation outputs.