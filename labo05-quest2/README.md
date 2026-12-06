# ue19-lab-05 – Générateur de blagues

Petite application Python 3 qui interroge l'API publique
[Official Joke API](https://official-joke-api.appspot.com/random_joke)
avec la librairie [requests](https://docs.python-requests.org/) et affiche une blague aléatoire.

## Fonctionnalités

- Envoie une requête HTTP GET à l'API (aucune clé d'API nécessaire).
- Affiche le type de blague, la question et la chute.
- Affiche un message d'erreur clair si l'API est inaccessible.

Exemple de sortie :

```
[general]
Why did the scarecrow win an award?
-> Because he was outstanding in his field.
```

## Structure du projet

| Fichier            | Rôle                                              |
|--------------------|---------------------------------------------------|
| `app.py`           | Programme qui interroge l'API et affiche la blague |
| `requirements.txt` | Dépendances Python                                |
| `Dockerfile`       | Construction de l'image du conteneur              |

## Lancer avec Docker (recommandé)

Prérequis : [Docker](https://docs.docker.com/get-docker/) installé.

```bash
git clone https://github.com/<votre-utilisateur>/ue19-lab-05.git
cd ue19-lab-05
docker build -t joke-app .
docker run --rm joke-app
```

## Lancer sans Docker

Prérequis : Python 3.8 ou plus récent.

```bash
pip install -r requirements.txt
python app.py
```
