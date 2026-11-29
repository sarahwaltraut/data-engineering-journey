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