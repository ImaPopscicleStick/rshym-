how to run this: 
from fastapi import FastAPI
import requests
import math

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Infinite Hallway API is running!"}



@app.get("/search")
def search_location(q: str):

    if not q.strip():
        return {"success": False, "results": []}

    url = "https://photon.komoot.io/api/"

    params = {
        "q": q,
        "limit": 400,
        "lang": "en"
    }

    headers = {
        "User-Agent": "InfiniteHallway/1.0"
    }

    try:
        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

    except requests.RequestException as error:
        print("Photon error:", error)

        return {
            "success": False,
            "results": []
        }

    results = []

    for feature in data.get("features", []):

        properties = feature.get("properties", {})
        coordinates = feature.get("geometry", {}).get("coordinates", [])

        if len(coordinates) != 2:
            continue

        name = properties.get("name") or properties.get("street")

        if not name:
            continue

        parts = [name]

        for field in ["district", "city", "state", "country"]:
            value = properties.get(field)

            if value and value not in parts:
                parts.append(value)

        results.append({
            "name": ", ".join(parts),
            "latitude": coordinates[1],
            "longitude": coordinates[0]
        })

    return {
        "success": True,
        "results": results
    }
