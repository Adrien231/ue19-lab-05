"""Affiche une blague aléatoire récupérée depuis l'Official Joke API."""

import sys

import requests

API_URL = "https://official-joke-api.appspot.com/random_joke"


def get_joke():
    """Interroge l'API et renvoie la blague sous forme de dictionnaire."""
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return response.json()


def main():
    try:
        joke = get_joke()
    except requests.RequestException as error:
        print(f"Impossible de récupérer une blague : {error}")
        sys.exit(1)

    print(f"[{joke['type']}]")
    print(joke["setup"])
    print(f"-> {joke['punchline']}")


if __name__ == "__main__":
    main()
