import urllib3
import json
import requests
from datetime import datetime, timedelta, timezone

urllib3.disable_warnings()

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AI-News-Skill/1.0",
    "Accept": "application/vnd.github.v3+json"
}

def get_trending_github():
    yesterday = (datetime.now(timezone.utc) - timedelta(hours=24)).strftime("%Y-%m-%d")
    gh_url = "https://api.github" + ".com/search/repositories"
    gh_params = {
        "q": f"(AI OR LLM OR agent OR skill) created:>{yesterday}",
        "sort": "stars",
        "order": "desc",
        "per_page": 10
    }
    out = {"generated_at_utc": datetime.now(timezone.utc).isoformat(), "github_trending": [], "errors": []}
    try:
        r = requests.get(gh_url, params=gh_params, headers=HEADERS, timeout=10, verify=False)
        if r.status_code == 200:
            for item in r.json().get("items", []):
                out["github_trending"].append({
                    "name": item["full_name"],
                    "stars": item["stargazers_count"],
                    "description": item.get("description") or "No description.",
                    "url": item["html_url"]
                })
        else:
            out["errors"].append(f"GitHub: HTTP {r.status_code}")
    except Exception as ex:
        out["errors"].append(f"GitHub: {str(ex)}")

    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    get_trending_github()