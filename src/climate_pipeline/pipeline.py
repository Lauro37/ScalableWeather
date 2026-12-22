import cdsapi
from climate_pipeline.fetch import fetch_batch

def run_pipeline(batches):
    client=cdsapi.Client()
    for dataset, request, target in batches:
        batch=fetch_batch(client,
                    dataset,
                    request,
                    target)
        print(batch)
        batch.close()