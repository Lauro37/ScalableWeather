import cdsapi
from climate_pipeline.fetch import fetch_batch

def run_pipeline(url):
    batch=fetch_batch(url)
    return(batch)