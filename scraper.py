import requests
import json
import os

# GitHub Search API - GSI এবং Treble রিলেটেড প্রজেক্ট খোঁজার জন্য
SEARCH_URL = "https://api.github.com/search/repositories"
QUERY = "GSI OR treble OR phhusson in:name,description"

headers = {
    "Accept": "application/vnd.github.v3+json"
}

# রেট লিমিট এড়াতে GITHUB_TOKEN ব্যবহার করা হচ্ছে
token = os.getenv("GITHUB_TOKEN")
if token:
    headers["Authorization"] = f"token {token}"

params = {
    "q": QUERY,
    "sort": "updated",  # সবচেয়ে নতুন আপডেট হওয়া প্রজেক্ট আগে আসবে
    "order": "desc",
    "per_page": 60      # একবারে ৬০টি প্রজেক্ট আনবে (প্রয়োজনে বাড়াতে পারেন)
}

try:
    response = requests.get(SEARCH_URL, headers=headers, params=params)
    response.raise_for_status()
    data = response.json()
    
    repos = []
    for item in data.get("items", []):
        repos.append({
            "name": item["name"],
            "full_name": item["full_name"],
            "description": item["description"],
            "stars": item["stargazers_count"],
            "updated_at": item["updated_at"],
            "url": item["html_url"],
            "releases_url": item["html_url"] + "/releases"
        })

    # JSON ফাইলে ডেটা সেভ করা
    with open("repos.json", "w", encoding="utf-8") as f:
        json.dump(repos, f, indent=4, ensure_ascii=False)
        
    print(f"Successfully saved {len(repos)} repositories to repos.json")

except Exception as e:
    print(f"Error fetching data: {e}")
