import sys

import tweepy

# Credenciales de la API de X (Twitter)
consumer_key = "--"
consumer_secret = "--"
access_token = "--"
access_token_secret = "--"

# Authenticate with your credentials to be able to use the X API:
client = tweepy.Client(
    consumer_key=consumer_key, consumer_secret=consumer_secret,
    access_token=access_token, access_token_secret=access_token_secret
)

# Twittear
def menu_X():
    print("----- X -----")
    print("Opciones:\n1.-Publicar\n2.-Ver ultimo tweet\n0.-Salir\n")
    opcion = int(input("Opcion: "))
    return opcion


while True:
    opcion = menu_X()
    if opcion == 0:
        print("Saliendo del programa...")
        sys.exit()
    elif opcion == 1:
        text = input("¿Qué está pasando?: ")
        client.create_tweet(text=text)
        print("Tweet enviado con éxito\n")
    elif opcion == 2:
        # Obtener los últimos tweets del usuario
        tweets = client.get_users_tweets(id="1213880628669636609", max_results=1)
        # Obtener el último tweet y su ID
        if tweets.data:
            last_tweet = tweets.data[0]  # El primer tweet en la lista es el más reciente
            print(f"Último tweet: {last_tweet.text}")
            print(f"ID del último tweet: {last_tweet.id}")
        else:
            print("No se encontraron tweets recientes.")

