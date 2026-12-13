import os
import requests

BASE_URL = (
    "https://api.restcountries.com/countries/v5"
    "?response_fields=names.common,capitals,region,population&limit=100"
)


def fetch_all_countries():
    """Fetch every country, 100 at a time, and return a list of clean dicts."""
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        exit()

    headers = {"Authorization": f"Bearer {api_key}"}
    raw_countries = []
    offset = 0
    more = True

    while more:
        url = f"{BASE_URL}&offset={offset}"

        try:
            response = requests.get(url, headers=headers)
        except requests.exceptions.RequestException:
            print("Error: Could not reach the server. Check your connection and try again.")
            exit()

        if response.status_code == 401:
            print("Error: Unauthorized (401). Check that your API key is correct.")
            exit()
        if response.status_code != 200:
            print(f"Error: Request failed with status code {response.status_code}.")
            exit()

        data = response.json()["data"]
        raw_countries.extend(data["objects"])
        more = data.get("meta", {}).get("more", False)
        offset += 100

    return [parse_country(item) for item in raw_countries]


def parse_country(item):
    """Turn one raw API object into a dict with name, capital, region, population."""
    capitals = item.get("capitals") or []
    capital = capitals[0].get("name", "N/A") if capitals else "N/A"

    return {
        "name": item.get("names", {}).get("common", "N/A"),
        "capital": capital,
        "region": item.get("region", "N/A"),
        "population": item.get("population", 0),
    }


def print_country(country):
    print(
        f"{country['name']} - Capital: {country['capital']} | "
        f"Region: {country['region']} | Population: {country['population']:,}"
    )


def search_by_name(countries):
    term = input("Search: ").strip().lower()
    matches = [c for c in countries if term in c["name"].lower()]

    if not matches:
        print(f"No countries found matching '{term}'.")
        return

    for country in matches:
        print_country(country)


def filter_by_region(countries):
    region = input("Region (e.g. Africa, Asia, Europe): ").strip().lower()
    matches = [c for c in countries if c["region"].lower() == region]

    if not matches:
        print(f"No countries found in region '{region}'.")
        return

    matches.sort(key=lambda c: c["population"], reverse=True)
    for country in matches:
        print_country(country)


def main():
    countries = fetch_all_countries()  # fetched once, before the menu loop

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            search_by_name(countries)
        elif choice == "2":
            filter_by_region(countries)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()