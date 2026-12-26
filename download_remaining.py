
import os
import json
import time
import requests

from io import BytesIO
from PIL import Image

OUTPUT_DIR = "static/species_images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

BIRDS = {
    "Indian-Grey-Hornbill": [
        "Indian grey hornbill bird",
        "Indian grey hornbill Ocyceros",
        "Ocyceros birostris"
    ],
    "Indian-Peacock": [
        "Indian peafowl male",
        "Indian peacock Pavo cristatus",
        "Peacock displaying feathers"
    ],
    "Indian-Roller": [
        "Indian blue roller bird",
        "Indian roller Coracias benghalensis",
        "Coracias benghalensis bird"
    ],
    "Ruddy-Shelduck": [
        "Brahminy duck bird",
        "Ruddy shelduck Tadorna ferruginea",
        "Tadorna ferruginea bird"
    ]
}

API = "https://commons.wikimedia.org/w/api.php"

session = requests.Session()
session.headers.update({
    "User-Agent": "AvianVisionStudentProject/1.0 (educational project)"
})


def get_json(params):

    for attempt in range(5):

        response = session.get(
            API,
            params=params,
            timeout=40
        )

        if response.status_code == 429:

            wait = 60 * (attempt + 1)
            print(f"Rate limited. Waiting {wait} seconds...")
            time.sleep(wait)
            continue

        response.raise_for_status()
        return response.json()

    raise Exception("Wikimedia rate limit prevented the request.")


def find_candidates(term):

    search_params = {
        "action": "query",
        "list": "search",
        "srsearch": term,
        "srnamespace": 6,
        "srlimit": 10,
        "format": "json"
    }

    data = get_json(search_params)

    results = data.get("query", {}).get("search", [])

    if not results:
        return []

    page_ids = "|".join(str(item["pageid"]) for item in results)

    info_params = {
        "action": "query",
        "pageids": page_ids,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata",
        "iiurlwidth": 1200,
        "format": "json"
    }

    info_data = get_json(info_params)

    candidates = []

    for page in info_data.get("query", {}).get("pages", {}).values():

        image_info = page.get("imageinfo", [])

        if not image_info:
            continue

        info = image_info[0]
        metadata = info.get("extmetadata", {})

        candidates.append({
            "title": page.get("title", ""),
            "url": info.get("thumburl") or info.get("url"),
            "artist": metadata.get("Artist", {}).get("value", "Unknown"),
            "license": metadata.get(
                "LicenseShortName", {}
            ).get("value", "Not specified"),
            "license_url": metadata.get(
                "LicenseUrl", {}
            ).get("value", "")
        })

    return candidates


def download_bird(filename, search_terms):

    output_path = os.path.join(
        OUTPUT_DIR,
        filename + ".jpg"
    )

    if os.path.exists(output_path):
        print("Already exists:", filename)
        return True

    for term in search_terms:

        print("\nSearching:", term)

        try:
            candidates = find_candidates(term)
        except Exception as error:
            print("Search error:", error)
            continue

        for candidate in candidates:

            try:

                response = session.get(
                    candidate["url"],
                    timeout=40
                )

                response.raise_for_status()

                image = Image.open(
                    BytesIO(response.content)
                ).convert("RGB")

                image.thumbnail((1200, 900))

                image.save(
                    output_path,
                    "JPEG",
                    quality=88,
                    optimize=True
                )

                print("Downloaded:", output_path)

                return True

            except Exception as error:

                print("Image download failed:", error)

        time.sleep(10)

    print("Still missing:", filename)
    return False


# Preserve existing attribution records.
attribution_path = os.path.join(
    OUTPUT_DIR,
    "attributions.json"
)

if os.path.exists(attribution_path):

    with open(attribution_path, "r", encoding="utf-8") as file:
        attributions = json.load(file)

else:
    attributions = {}


failed = []

for filename, terms in BIRDS.items():

    success = download_bird(filename, terms)

    if not success:
        failed.append(filename)

    time.sleep(12)


with open(attribution_path, "w", encoding="utf-8") as file:
    json.dump(attributions, file, indent=4, ensure_ascii=False)


print("\n========== FINAL FOUR SUMMARY ==========")
print("Successfully downloaded:", 4 - len(failed))
print("Still missing:", len(failed))

for name in failed:
    print("-", name)
