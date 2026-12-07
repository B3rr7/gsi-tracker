import requests
import json
import os
import time

# এখানে একাধিক সার্চ কুয়েরি দেওয়া হলো যাতে কোনো বিখ্যাত GSI বা Custom ROM বাদ না পড়ে
QUERIES = [
    # 1. বিখ্যাত GSI ডেভেলপার ও টিম
    "user:TrebleDroid OR user:phhusson OR user:AndyYan OR user:ponces OR user:eremitein OR user:nipil",
    
    # 2. গিটহাব ট্যাগ (Topics)
    "topic:gsi OR topic:project-treble OR topic:treble",
    
    # 3. পপুলার কাস্টম রমের GSI ভার্সন
    '"LineageOS GSI" OR "PixelExperience GSI" OR "crDroid GSI" OR "EvolutionX GSI" OR "DerpFest GSI" OR "ProjectElixir GSI" OR "ArrowOS GSI"',
    
    # 4. স্পেসিফিক কিওয়ার্ড
    '"Generic System Image" OR "treble_build_aosp" OR "treble_app"'
]

headers = {
    "Accept": "application/vnd.github.v3+json"
}

token = os.getenv("GITHUB_TOKEN")
if token:
    headers["Authorization"] = f"token {token}"

all_repos = {}

print("Starting to fetch GSI repositories...")

# প্রতিটি কুয়েরি আলাদা করে রান করানো হচ্ছে
for q in QUERIES:
    params = {
        "q": q,
        "sort": "stars",
        "order": "desc",
        "per_page": 100 # প্রতি কুয়েরি থেকে টপ ১০০টি প্রজেক্ট আনবে
    }
    
    try:
        response = requests.get("https://api.github.com/search/repositories", headers=headers, params=params)
        response.raise_for_status()
        data = response.json()
        
        for item in data.get("items", []):
            # ফেক বা অখ্যাত ডামি ফর্কগুলো বাদ দেওয়ার জন্য ৫ স্টারের নিচে থাকা প্রজেক্ট ইগনোর করা হচ্ছে
            if item["stargazers_count"] >= 5:
                repo_id = item["id"]
                
                # ডুপ্লিকেট প্রজেক্ট বাদ দেওয়া (যদি একই প্রজেক্ট দুটি কুয়েরিতে চলে আসে)
                if repo_id not in all_repos:
                    all_repos[repo_id] = {
                        "name": item["name"],
                        "full_name": item["full_name"],
                        "description": item["description"],
                        "stars": item["stargazers_count"],
                        "updated_at": item["updated_at"],
                        "url": item["html_url"],
                        "releases_url": item["html_url"] + "/releases"
                    }
                    
        print(f"Fetched query: {q[:30]}... | Total unique repos so far: {len(all_repos)}")
        
        # গিটহাবের রেট-লিমিট (Rate Limit) এড়ানোর জন্য ২ সেকেন্ড অপেক্ষা
        time.sleep(2) 
        
    except Exception as e:
        print(f"Error fetching query '{q}': {e}")

# ডিকশনারি থেকে লিস্টে কনভার্ট করা এবং লেটেস্ট আপডেটের সময় অনুযায়ী সাজানো (Sort)
repo_list = list(all_repos.values())
repo_list.sort(key=lambda x: x["updated_at"], reverse=True)

# JSON ফাইলে সেভ করা
with open("repos.json", "w", encoding="utf-8") as f:
    json.dump(repo_list, f, indent=4, ensure_ascii=False)
    
print(f"\nSuccessfully saved {len(repo_list)} authentic GSI & Custom ROM repositories to repos.json")
