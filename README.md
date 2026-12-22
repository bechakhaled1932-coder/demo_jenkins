# Démo CI/CD avec Jenkins, Docker et FastAPI

Pipeline Jenkins qui teste une API FastAPI, construit son image Docker et la déploie en local à chaque nouveau commit.

## Pipeline

```mermaid
flowchart LR
    A[git push] --> B[Poll SCM]
    B --> C[Install]
    C --> D[Test]
    D --> E[Build]
    E --> F[Deploy]
```

| Étape | Rôle |
|---|---|
| Poll SCM | Jenkins vérifie le dépôt environ toutes les 2 minutes |
| Install | Crée un environnement virtuel Python et installe les dépendances |
| Test | Lance les tests avec pytest ; un échec arrête le pipeline |
| Build | Construit l'image `demo-api:<numéro du build>` |
| Deploy | Remplace le conteneur `demo-api` et vérifie qu'il répond |

## Structure

```
.
├── main.py              # API FastAPI
├── test_main.py         # Tests
├── requirements.txt
├── Dockerfile           # Image de l'API
├── Jenkinsfile          # Définition du pipeline
└── jenkins/Dockerfile   # Jenkins avec Python et le client Docker
```

## Installation

Prérequis : Linux avec Docker, et les ports 9090 et 8000 libres.

### 1. Construire et lancer Jenkins

```bash
docker build --network host -t jenkins-docker jenkins/

docker run -d --name jenkins \
  -p 127.0.0.1:9090:8080 \
  -v jenkins_home:/var/jenkins_home \
  -v /var/run/docker.sock:/var/run/docker.sock \
  --group-add $(stat -c '%g' /var/run/docker.sock) \
  jenkins-docker
```

- Si le conteneur ne résout pas les noms de domaine, ajouter `--dns 8.8.8.8 --dns 1.1.1.1`.
- Si SELinux bloque l'accès au socket Docker, ajouter `--security-opt label=disable`.

Ouvrir http://localhost:9090. Le mot de passe initial s'obtient avec :

```bash
docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

Installer ensuite les plugins suggérés et créer un compte admin.

### 2. Ajouter le secret

Dans **Manage Jenkins → Credentials**, créer un credential global de type **Secret text** avec l'ID `api-token`.

### 3. Créer le job

1. **New Item → Pipeline**
2. **Definition** : *Pipeline script from SCM*, **SCM** : *Git*
3. **Repository URL** : `https://github.com/bechakhaled1932-coder/demo_jenkins.git`
4. **Branch** : `*/main`, **Script Path** : `Jenkinsfile`
5. Enregistrer, puis lancer **Build Now** une première fois pour activer le déclencheur

## API

| Route | Description |
|---|---|
| `GET /` | Message d'accueil |
| `GET /add/{a}/{b}` | Addition de deux entiers |
| `GET /secret` | Route protégée par l'en-tête `x-token` |

```bash
curl http://localhost:8000/add/2/3
curl -H "x-token: VOTRE_TOKEN" http://localhost:8000/secret
```

## Limites

Ce projet est une démo d'apprentissage, à ne pas utiliser tel quel en production.

- Le montage de `docker.sock` donne à Jenkins un accès équivalent à root sur la machine.
- Les builds s'exécutent sur le contrôleur Jenkins, sans agent dédié.
- Le déploiement interrompt brièvement le service et n'a pas de rollback automatique.
- Le secret reste lisible avec `docker inspect demo-api`.
