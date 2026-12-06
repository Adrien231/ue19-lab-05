# Image de base : python 3 officielle
FROM python:3.12-slim

# Dossier de travail dans le conteneur
WORKDIR /app

# Installation des dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code source dans l'image
COPY app.py .

# Exécution avec un utilisateur non-root
RUN useradd --create-home appuser
USER appuser

# Commande exécutée au lancement du conteneur
CMD ["python", "app.py"]
