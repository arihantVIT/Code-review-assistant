import requests


GITHUB_TOKEN = ""

owner = "arihantVIT"
repo = "Spaceship-Titanic-Kaggle-Competition"
pull_number = 1

url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pull_number}/files"

params = {
    "state": "open",
    "per_page": 100
}

headers ={
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {GITHUB_TOKEN}",
}

response = requests.get(
    url=url,
    headers=headers,
    params=params
)

print(response.status_code)



if response.status_code == 200:
    files = response.json()

    for file in files:
        print("\nFile:", file["filename"])
        print("Status:", file["status"])
        print("Additions:", file["additions"])
        print("Deletions:", file["deletions"])

        print("\nCode changes:")
        print(file.get("patch", "Patch unavailable"))


else:
    print("Error:", response.status_code)