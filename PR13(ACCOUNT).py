import requests


username = input("Введіть GitHub username: ")

url = f"https://api.github.com/users/{username}"

response = requests.get(url)

if response.status_code == 200:
    user = response.json()

    print("\nІнформація про користувача:")
    print("-" * 40)
    print(f"{'Поле':20} | Значення")
    print("-" * 40)
    print(f"{'Login':20} | {user['login']}")
    print(f"{'Name':20} | {user['name']}")
    print(f"{'Followers':20} | {user['followers']}")
    print(f"{'Following':20} | {user['following']}")
    print(f"{'Public repos':20} | {user['public_repos']}")
    print(f"{'Location':20} | {user['location']}")
else:
    print("Користувача не знайдено.")