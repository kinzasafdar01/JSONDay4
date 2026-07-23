import requests
def get_random_users(count):

#using public API
    url = f"https://randomuser.me/api/?results={count}"
    response = requests.get(url)

# getting data from json
    userdata = response.json()
    users = []

    for i in userdata["results"]:
        user_info = {
                    "name": i["name"]["first"] + " " + i["name"]["last"],
                    "email": i["email"],
                    "country": i["location"]["country"]
                }

#add to the users list
        users.append(user_info)
    return users
#getting 2 random users
users = get_random_users(2)
for i in users:
    print(i)