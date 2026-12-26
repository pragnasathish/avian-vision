
import os
import json
import time
import requests

from io import BytesIO
from PIL import Image

OUTPUT_DIR = "static/species_images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

BIRDS = {
    "Asian-Green-Bee-Eater": ("Asian green bee eater", "Merops orientalis"),
    "Brown-Headed-Barbet": ("Brown headed barbet", "Psilopogon zeylanicus"),
    "Cattle-Egret": ("Cattle egret", "Bubulcus ibis"),
    "Common-Kingfisher": ("Common kingfisher", "Alcedo atthis"),
    "Common-Myna": ("Common myna", "Acridotheres tristis"),
    "Common-Rosefinch": ("Common rosefinch", "Carpodacus erythrinus"),
    "Common-Tailorbird": ("Common tailorbird", "Orthotomus sutorius"),
    "Coppersmith-Barbet": ("Coppersmith barbet", "Psilopogon haemacephalus"),
    "Forest-Wagtail": ("Forest wagtail", "Dendronanthus indicus"),
    "Gray-Wagtail": ("Gray wagtail", "Motacilla cinerea"),
    "Hoopoe": ("Hoopoe bird", "Upupa epops"),
    "House-Crow": ("House crow", "Corvus splendens"),
    "Indian-Grey-Hornbill": ("Indian grey hornbill", "Ocyceros birostris"),
    "Indian-Peacock": ("Indian peacock", "Pavo cristatus"),
    "Indian-Pitta": ("Indian pitta", "Pitta brachyura"),
    "Indian-Roller": ("Indian roller bird", "Coracias benghalensis"),
    "Jungle-Babbler": ("Jungle babbler", "Argya striata"),
    "Northern-Lapwing": ("Northern lapwing", "Vanellus vanellus"),
    "Red-Wattled-Lapwing": ("Red wattled lapwing", "Vanellus indicus"),
    "Ruddy-Shelduck": ("Ruddy shelduck", "Tadorna ferruginea"),
    "Rufous-Treepie": ("Rufous treepie", "Dendrocitta vagabunda"),
    "Sarus-Crane": ("Sarus crane", "Antigone antigone"),
    "White-Breasted-Kingfisher": ("White throated kingfisher", "Halcyon smyrnensis"),
    "White-Breasted-Waterhen": ("White breasted waterhen", "Amaurornis phoenicurus"),
    "White-Wagtail": ("White wagtail", "Motacilla alba")
}

API = "https://commons.wikimedia.org/w/api.php"

session = requests.Session()

session.headers.update({
    "User-Agent": "AvianVisionBirdProject/1.0 (educational image library; contact project maintainer)"
})

attributions = {}
failed = []


def request_with_retry(params):

    for attempt in range(4):

        try:

            response = session.get(
                API,
                params=params,
                timeout=40
            )

            if response.status_code == 429:

                wait_time = 30 * (attempt + 1)

                print(
                    f"Rate limited. Waiting {wait_time} seconds..."
                )

                time.sleep(wait_time)
                continue

            response.raise_for_status()

            return response.json()

        except requests.RequestException as error:

            wait_time = 10 * (attempt + 1)

            print("Request error:", error)
            print(f"Retrying in {wait_time} seconds...")

            time.sleep(wait_time)

    raise Exception("Request failed after multiple attempts.")


def search_commons(search_term):

    params = {
        "action": "query",
        "list": "search",
        "srsearch": search_term,
        "srnamespace": 6,
        "srlimit": 10,
        "format": "json"
    }

    data = request_with_retry(params)

    results = data.get("query", {}).get("search", [])

    if not results:
        return []

    page_ids = "|".join(
        str(page["pageid"]) for page in results
    )

    image_params = {
        "action": "query",
        "pageids": page_ids,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata",
        "iiurlwidth": 1200,
        "format": "json"
    }

    image_data = request_with_retry(image_params)

    candidates = []

    pages = image_data.get("query", {}).get("pages", {})

    for page in pages.values():

        image_info = page.get("imageinfo", [])

        if not image_info:
            continue

        info = image_info[0]

        url = info.get("thumburl") or info.get("url")

        if not url:
            continue

        metadata = info.get("extmetadata", {})

        license_name = metadata.get(
            "LicenseShortName", {}
        ).get("value", "License not specified")

        license_url = metadata.get(
            "LicenseUrl", {}
        ).get("value", "")

        artist = metadata.get(
            "Artist", {}
        ).get("value", "Unknown")

        candidates.append({
            "title": page.get("title", ""),
            "url": url,
            "license": license_name,
            "license_url": license_url,
            "artist": artist
        })

    return candidates


def download_image(bird_name, common_name, scientific_name):

    output_path = os.path.join(
        OUTPUT_DIR,
        bird_name + ".jpg"
    )

    # Do not download an image that already exists.
    if os.path.exists(output_path):

        print("Already downloaded. Skipping:", bird_name)
        return True

    search_terms = [
        common_name,
        scientific_name
    ]

    for search_term in search_terms:

        print(f"Searching {bird_name} using: {search_term}")

        try:

            candidates = search_commons(search_term)

        except Exception as error:

            print("Search failed:", error)
            continue

        for candidate in candidates:

            try:

                response = session.get(
                    candidate["url"],
                    timeout=40
                )

                if response.status_code == 429:

                    print("Image server rate limited the request.")
                    time.sleep(30)
                    continue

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

                attributions[bird_name] = {
                    "scientific_name": scientific_name,
                    "commons_file": candidate["title"],
                    "photographer": candidate["artist"],
                    "license": candidate["license"],
                    "license_url": candidate["license_url"]
                }

                print("Downloaded:", output_path)

                time.sleep(5)

                return True

            except Exception as error:

                print("Candidate failed:", error)
                time.sleep(5)

        # Pause between alternative searches.
        time.sleep(8)

    print("Could not find a usable image:", bird_name)

    return False


print("\nStarting bird image downloads...\n")

for bird_name, names in BIRDS.items():

    common_name, scientific_name = names

    try:

        success = download_image(
            bird_name,
            common_name,
            scientific_name
        )

        if not success:
            failed.append(bird_name)

    except Exception as error:

        print("Unexpected error:", error)
        failed.append(bird_name)

    # Be considerate to Wikimedia servers.
    time.sleep(8)


# Save attribution information.
attribution_path = os.path.join(
    OUTPUT_DIR,
    "attributions.json"
)

with open(
    attribution_path,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        attributions,
        file,
        indent=4,
        ensure_ascii=False
    )


downloaded = sum(
    1 for bird in BIRDS
    if os.path.exists(
        os.path.join(OUTPUT_DIR, bird + ".jpg")
    )
)

print("\n========== FINAL SUMMARY ==========")
print("Total species:", len(BIRDS))
print("Images present:", downloaded)
print("Images still missing:", len(BIRDS) - downloaded)

if failed:

    print("\nSpecies requiring another attempt:")

    for bird in failed:
        print("-", bird)

print("\nAttribution file:", attribution_path)
print("\nDownload process finished.")
