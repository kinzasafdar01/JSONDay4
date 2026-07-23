import requests
def get_random_users(count):

#using oublic API
    url = f"https://randomuser.me/api/?results={count}"
    response = requests.get(url)

# getting data from json
    data = response.json()
    users = []

    for user in data["results"]:
        user_info = {
                    "name": user["name"]["first"] + " " + user["name"]["last"],
                    "email": user["email"],
                    "country": user["location"]["country"]
                }

#add to the users list
        users.append(user_info)
    return users
#getting 2 random users
users = get_random_users(2)
for user in users:
    print(user)