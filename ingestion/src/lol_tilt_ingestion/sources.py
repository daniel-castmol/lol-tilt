import dlt
from .riot_client import RiotClient

@dlt.resource(name="matches", write_disposition="append", primary_key="match_id", max_table_nesting=0)
def matches(cursor=dlt.sources.incremental("game_end_timestamp", initial_value=0)):
    client = RiotClient()
    puuid = client.puuid_by_riot_id("ProteinMan", "420g")
    # cursor.last_value = highest game_end_timestamp dlt saw last run (ms!)
    start_s = cursor.last_value // 1000 + 1
    for match_id in client.match_ids(puuid, start_time=start_s, count=100):
        m = client.match(match_id)
        yield {
            "match_id": m["metadata"]["matchId"],
            "game_end_timestamp": m["info"]["gameEndTimestamp"],
            "raw": m,  # whole JSON preserved
        }