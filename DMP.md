# Data Management Plan (DMP)

- **Dataset & Provenance:** ERA5 single-levels ARCO Zarr (surface subset, time-chunked); see `access.md`.
- **License:** CC-BY 4.0 for upstream ERA5; specify repository code license (e.g., MIT or Apache-2.0).
- **Storage & Retention:** Raw Zarr/NetCDF caches are ephemeral and excluded via `.gitignore`. Derived summaries and manifests are versioned per release tag.
- **Reproducibility:** Pin `time` slices, baseline reference periods, and container/dependency lockfiles in experiment configs.
- **Access & Privacy:** No personal or IoT-restricted data is committed; CDS API keys stay in environment variables.