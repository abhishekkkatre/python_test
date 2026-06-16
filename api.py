import requests
import json

try:
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)

    if response.status_code == 200:
        users = response.json()

        for user in users:
            print("name :-", user["name"])
            print("email:-", user["email"])
            print("phone:-", user["phone"])
            print()

        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)

        print("total users fetched:", len(users))

    else:
        print("failed to fetch data")

except requests.exceptions.RequestException as e:
    print("API error:", e)

except Exception as e:
    print("error:", e)

finally:
    print("program completed")