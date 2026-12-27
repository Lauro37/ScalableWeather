import cdsapi
from climate_pipeline.fetch import fetch_arco

def run_pipeline(url):
    batch=fetch_arco(url)
    return(batch)