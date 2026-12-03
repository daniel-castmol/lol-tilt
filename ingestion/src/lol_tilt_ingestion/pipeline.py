import dlt
from lol_tilt_ingestion.sources import matches
from lol_tilt_ingestion.riot_client import RiotClient 

def run():
    pipeline = dlt.pipeline(
        pipeline_name="riot_matches",
        destination=dlt.destinations.filesystem(
            bucket_url="s3://lol-tilt-datalake-959512620326/bronze"
        ),
        dataset_name="riot",
    )
    info = pipeline.run(matches, loader_file_format="jsonl")
    print(info)

if __name__ == "__main__":
    run()