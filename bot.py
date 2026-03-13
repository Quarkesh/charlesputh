from instagrapi import Client
import time
import os

USERNAME = os.getenv("IG_USERNAME")
PASSWORD = os.getenv("IG_PASSWORD")
TARGET = "charlieputh"

cl = Client()
cl.login(USERNAME, PASSWORD)

user_id = cl.user_id_from_username(TARGET)

# load day counter
if os.path.exists("day_counter.txt"):
    with open("day_counter.txt", "r") as f:
        day = int(f.read())
else:
    day = 1

last_post_id = None

while True:
    posts = cl.user_medias(user_id, 1)
    latest_post = posts[0]

    if latest_post.id != last_post_id:
        comment = f"day {day} of asking charlie to drop so dellusional"

        cl.media_comment(latest_post.id, comment)
        print("Commented:", comment)

        day += 1

        # save new day value
        with open("day_counter.txt", "w") as f:
            f.write(str(day))

        last_post_id = latest_post.id

    time.sleep(120)
