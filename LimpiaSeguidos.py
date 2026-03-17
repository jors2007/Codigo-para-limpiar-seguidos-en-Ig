from instagrapi import Client
import time

USERNAME = "TU_USUARIO"
PASSWORD = "TU_PASSWORD"

# Aqui es donde pones los nombres de usuario que no quieres que le bot elimine
PROTEGIDOS = [
    "laura777",
    "ejemplo_de_usuario"
]

cl = Client()
cl.login(USERNAME, PASSWORD)

print("Login exitoso")

user_id = cl.user_id_from_username(USERNAME)

following = cl.user_following(user_id)

print("Total seguidos:", len(following))

for user in following.values():

    username = user.username

    if username in PROTEGIDOS:
        print("Protegido:", username)
        continue

    print("Unfollow:", username)

    cl.user_unfollow(user.pk)

    time.sleep(2)

print("Proceso terminado")