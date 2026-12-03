import time
import boto3
import requests

REGIONAL = "https://americas.api.riotgames.com"

class RiotClient:
    def __init__(self):
        self._key = self._fetch_key()
        self._session = requests.Session()
        self._session.headers["X-Riot-Token"] = self._key

    def _fetch_key(self):
        ssm = boto3.client("ssm")
        response = ssm.get_parameter(Name="/lol-tilt/riot-api-key", WithDecryption=True)
        return response["Parameter"]["Value"]

    def _get(self, path: str, params: dict = None):
        RETRYABLE = {429, 500, 502, 503, 504}
        url = f"{REGIONAL}{path}"
        for attempt in range(5):
            response = self._session.get(url, params=params, timeout=10)
            if response.status_code not in RETRYABLE:
                break
            retry_after = int(response.headers.get("Retry-After", 2 ** attempt))
            time.sleep(retry_after)
        response.raise_for_status()
        return response.json()


    def puuid_by_riot_id(self, name: str, tag: str) -> str:
        path = f"/riot/account/v1/accounts/by-riot-id/{name}/{tag}"
        data = self._get(path)
        return data["puuid"]

    def match_ids(self, puuid: str, start_time: int = None, end_time: int = None, queue: int = None, match_type: str = None, start: int = 0, count: int = 100) -> list:
        path = f"/lol/match/v5/matches/by-puuid/{puuid}/ids"
        params = {"start": start, "count": count}
        if start_time is not None:
            params["startTime"] = start_time
        if end_time is not None:
            params["endTime"] = end_time
        if queue is not None:
            params["queue"] = queue
        if match_type is not None:
            params["type"] = match_type
        return self._get(path, params=params)

    def match(self, match_id: str) -> dict:
        path = f"/lol/match/v5/matches/{match_id}"
        return self._get(path)
    
if __name__ == "__main__":
    c = RiotClient()
    puuid = c.puuid_by_riot_id("ProteinMan", "420g")
    print(puuid)
    ids = c.match_ids(puuid, start_time=1733011200)
    print(ids[:5])
    print(c.match(ids[0]))