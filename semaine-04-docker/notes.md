1- Quelle est la différence entre une image et un conteneur ?
Une image est un modèle figé qui comprend un programme et son environnement tant disi que le conteneur est une instance en marche d'une image.p

2- Tu lances docker run --name pg -d postgres:16, sans -e POSTGRES_PASSWORD=.... Que se passe-t-il ? Comment le vérifier ?
postgre refuse de demarrer dans le conteneur sans le mot de passe de l'administrateur. On peut faire docker ps -a puis ps logs pg pour voir le message d'erreur exact.

3- Pourquoi docker ps n'affiche-t-il pas le conteneur hello-world, alors que docker ps -a l'affiche ?
Parce que docker ps n'affiche que les conteneurs démarrés or docker ps -a affiche aussi ceux en arrêt.

4- Pourquoi faut-il écrire postgres:16 plutôt que postgres tout court ?
Il faut versionner parce que sinon docker utilise automatiquement la dernière version, ce qui peut nuire au fonctionnement du programme si il exige une version précise de postgres.

5- Tu supprimes un conteneur PostgreSQL avec docker rm. Que deviennent les tables que tu y avais créées ?
Ils sont aussi supprimés.

6- Tu lances un conteneur avec -p 5433:5432. Sur quel port te connectes-tu depuis Ubuntu ? Et sur quel port PostgreSQL écoute-t-il dans le conteneur ?
5433 pour ubuntu et 5432 pour le conteneur.

7- Tu supprimes pg-ligue1 avec docker rm -f, puis tu le recrées avec -v pg-data:/var/lib/postgresql/data. Tes 306 matchs sont-ils encore là ? Et si tu l'avais recréé sans l'option -v ? Ils sont encore là si je les ai créé avec l'option -v mais sans le -v docker aurait créé un volume vierge.

8- Tu recrées le conteneur avec le même volume, mais avec POSTGRES_PASSWORD=nouveau. Quel mot de passe fonctionne pour te connecter ? Pourquoi ? C'est le mot de passe au premier lancement qui fonctionne. POSTGRES_PASSWORD, POSTGRES_USER et POSTGRES_DB ne sont lus qu'à l'initialisation, quand le volume est vide. Ici, le volume contient déjà une base, avec ses utilisateurs et leurs mots de passe. PostgreSQL la réutilise telle quelle et ignore les variables.

9- Dans psql, tu écris COPY matchs FROM 'data/matchs_2425.csv' ... au lieu de \copy. Que se passe-t-il, et pourquoi ?
COPY est exécuté par le serveur, qui tourne dans le conteneur. Il cherche donc le fichier dans le conteneur, où il n'existe pas.

10- Quelle commande supprime définitivement tes données : docker stop, docker rm ou docker volume rm ? docker volume rm

11 -Quelle est la différence entre RUN pip install ... et CMD ["python", "script.py"] ? À quel moment chacune s'exécute-t-elle ?
Run s'exécute une seule fois, pendant la construction de l'image or CMD s'exécute à chaque lancement d'un conteneur.


12- Un collègue écrit ce Dockerfile. Il modifie son script plusieurs fois par jour, et chaque construction prend 3 minutes. Pourquoi, et comment l'améliorer ?

dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "script.py"]

Le problème vient de COPY . . placé avant le RUN pip install, chaque modification du script change le contenu copié. Toutes les couches sont donc refaites y compris l'installation des bibliothèques.
Il faudrait d'abord copier requirements.txt seul, installer, puis copier le reste.
Avec COPY . ., il faut aussi un .dockerignore, pour ne pas copier le .venv ni les données dans l'image.


13- Dans le conteneur ligue1-charger, pourquoi PGHOST=localhost ne permet-il pas d'atteindre la base ?
Localhost désigne le conteneur lui-même. Le script chercherait donc PostgreSQL dans le conteneur ligue1-charger, où il n'y a pas de base, et obtiendrait un refus de connexion.

14- Avec ENTRYPOINT ["python", "stats.py"] et CMD ["/donnees/matchs_2425.csv"], quelle commande est exécutée par docker run ligue1-stats:1.0 /donnees/test.csv ?
La commande exécutée est ; python stats.py /donnees/test.csv

15- Pourquoi le mot de passe est-il passé avec -e au lancement, plutôt qu'écrit dans le Dockerfile avec ENV PGPASSWORD=motdepasse ?
un ENV PGPASSWORD=motdepasse est gravé dans l'image. Toute personne qui récupère l'image peut le lire.