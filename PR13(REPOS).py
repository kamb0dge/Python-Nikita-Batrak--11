import requests


username = input(
    "Введіть GitHub username: "
)

url = (
    f"https://api.github.com/users/"
    f"{username}/repos"
)

response = requests.get(url)

if response.status_code != 200:
    print("Помилка отримання даних.")
    exit()

repos = response.json()

print("\nСписок репозиторіїв:\n")

print(
    f"{'Назва':30}"
    f"{'Watchers':12}"
    f"{'Issues':12}"
    f"{'Forks':12}"
)

print("-" * 70)

max_forks_repo = None

for repo in repos:

    print(
        f"{repo['name'][:28]:30}"
        f"{repo['watchers_count']:12}"
        f"{repo['open_issues_count']:12}"
        f"{repo['forks_count']:12}"
    )

    if (
        max_forks_repo is None
        or repo["forks_count"]
        > max_forks_repo["forks_count"]
    ):
        max_forks_repo = repo

print("\nРепозиторій з найбільшою кількістю форків:")

print(
    f"Назва: "
    f"{max_forks_repo['name']}"
)

print(
    f"Кількість форків: "
    f"{max_forks_repo['forks_count']}"
)