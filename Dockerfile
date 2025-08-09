# *:・ﾟUtilise une image *:・
FROM python:3.11-alpine

# Définit le répertoire de travail dans le container
WORKDIR /app

# Copie le fichier requirements.txt
COPY requirements.txt .

# Installe les dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Copie le code source ☆ﾟ.*･｡ﾟ 
COPY app.py .

# Expose le port 4763
EXPOSE 4763

# Crée un utilisateur non-root pour la sécurité סּ_סּ
RUN adduser -D -s /bin/sh appuser
USER appuser

# Commande pour démarrer l'application
CMD ["python", "app.py"]