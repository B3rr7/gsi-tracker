import os
import json
import requests

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28"
}
if GITHUB_TOKEN:
    HEADERS["Authorization"] = f"Bearer {GITHUB_TOKEN}"

# এই লাইনটি ঠিক করা হয়েছে (https://github.com)
URL = "https://github.com"
PARAMS = {
    "q": 'topic:gsi OR "Generic System Image" OR "treble_experimentations"',
    "sort": "updated",
    "order": "desc",
    "per_page": 50
}

response = requests.get(URL, headers=HEADERS, params=PARAMS, timeout=15)
response.raise_for_status()
data = response.json()

projects = []
for item in data.get("items", []):
    projects.append({
        "name": item["full_name"],
        "url": item["html_url"],
        "releases_url": f"{item['html_url']}/releases",
        "description": item["description"] or "No description provided.",
        "stars": item["stargazers_count"],
        "updated_at": item["updated_at"][:10],
        "topics": item.get("topics", [])[:5]
    })

with open("repos.json", "w", encoding="utf-8") as f:
    json.dump(projects, f, indent=2)

print(f"Saved {len(projects)} GSI projects to repos.json")
