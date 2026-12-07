import requests
import json
import os

# শুধুমাত্র অ্যান্ড্রয়েড GSI ও Treble সম্পর্কিত সুনির্দিষ্ট কিওয়ার্ড এবং পপুলার ডেভেলপারদের নাম
QUERY = 'topic:gsi OR topic:project-treble OR "Generic System Image" OR "phhusson" OR "treble_build_aosp" OR "AndyYan"'

headers = {
    "Accept": "application/vnd.github.v3+json"
}

token = os.getenv("GITHUB_TOKEN")
if token:
    headers["Authorization"] = f"token {token}"

# আসল রমগুলো পাওয়ার জন্য সবচেয়ে পপুলার (Top Stars) প্রজেক্টগুলো ফেচ করবো
params = {
    "q": QUERY,
    "sort": "stars",
    "order": "desc",
    "per_page": 100 
}

try:
    response = requests.get("https://api.github.com/search/repositories", headers=headers, params=params)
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

    # ফেচ করা আসল প্রজেক্টগুলোকে লেটেস্ট আপডেটের সময় (Date) অনুযায়ী সাজানো হচ্ছে
    repos.sort(key=lambda x: x["updated_at"], reverse=True)

    with open("repos.json", "w", encoding="utf-8") as f:
        json.dump(repos, f, indent=4, ensure_ascii=False)
        
    print(f"Successfully saved {len(repos)} authentic GSI repositories to repos.json")

except Exception as e:
    print(f"Error fetching data: {e}")
