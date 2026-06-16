import requests

username = "kamb0dge"
url = f"https://api.github.com/users/{username}"

try:
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        name = data.get("name", "Не вказано")
        bio = data.get("bio", "Біографія відсутня")
        public_repos = data.get("public_repos", 0)

        print(f"--- Дані профілю GitHub: {username} ---")
        print(f"Ім'я: {name}")
        print(f"Про себе: {bio}")
        print(f"Кількість публічних репозиторіїв: {public_repos}")
    else:
        print(f"Помилка запиту. Код відповіді: {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"Виникла помилка при підключенні: {e}")
