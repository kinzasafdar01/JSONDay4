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
        print("user fetching failed")
        return []
    
users = get_random_users(2)
for i in users:
    print(i)

#Part3 Creating data
def create_post(title, body, user_id):
    url = "https://jsonplaceholder.typicode.com/posts"
    post = {

        "title": title,
        "body": body,
        "userId": user_id
    }

    try:
        response = requests.post(
            url,
            json=post,
        )

        if response.status_code == 201:
            print("Post created successfully")
            return response.json()
        else:
            print("Post creation failed")

    except requests.exceptions.Timeout:
        print("Request timed out")
    return None

postt = create_post(
    "submitting post request",
    "JSON integration",
    2
)
print(postt)

#Part4
while True:

    print("\n1.Get users")
    print("2.Create Post")
    print("3. Exit")

    choice = input("Choose option: ")
    if choice == "1":
        count = int(input("No. of users? "))
        users = get_random_users(count)
        for i in users:
            print(i)

    elif choice == "2":
        title = input("Title: ")
        body = input("Body: ")
        user_id = int(input("User ID: "))
        post = create_post(title, body, user_id)

        print(postt)

    elif choice == "3":
        print("Exit")
        break
    else:
        print("Invalid choice")
