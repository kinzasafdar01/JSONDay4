import requests


def get_random_users(count):

    if count <= 0:
        print("Count must be greater than 0")
        return []
    url = f"https://randomuser12.me/api/?results={count}"

    try:
        response = requests.get(url, timeout=5)

#checking HTTP errors
        response.raise_for_status()
#getting json data
        userdata = response.json()
        users = []

        for i in userdata["results"]:
            users.append({
                "name": i["name"]["first"] + " " + i["name"]["last"],
                "email": i["email"],
                "country": i["location"]["country"]
            })

        return users

    except requests.exceptions.RequestException:
        print("Failed to fetch users.")
        return []
    
users = get_random_users(2)
for i in users:
    print(i)