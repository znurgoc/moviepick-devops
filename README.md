# MoviePick | DevOps Project

A Dockerized movie recommendation application built with Django.

This project demonstrates practical DevOps skills, including
containerization, environment configuration, Docker Compose,
and container image distribution through Docker Hub.

## Technologies

- Python
- Django
- SQLite
- HTML & CSS
- Docker
- Docker Compose
- Docker Hub
- Git & GitHub

## Application Features

- Movie listing
- Movie detail pages
- Random movie recommendations
- Responsive user interface
- Django administration panel

## Project Architecture

```text
Browser
   |
   v
Localhost:8000
   |
   v
Docker Container
   |
   v
Django Application
   |
   v
SQLite Database
```

## Project Structure

```text
movie/
├── config/
├── movies/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   └── films.json
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Run with Docker Hub

Docker Hub image:

https://hub.docker.com/r/znurgoc/moviepick

Pull the image:

```bash
docker pull znurgoc/moviepick:1.1
```

Run the application:

```bash
docker run --rm -p 127.0.0.1:8000:8000 -e DEBUG=True znurgoc/moviepick:1.0
```

Open:

http://localhost:8000

Database migrations and sample movie data are automatically
loaded when the image starts.

Docker Hub authentication and repository access are required
while the image repository is private.

## Build from Source

```bash
git clone https://github.com/znurgoc/moviepick-devops.git
cd moviepick-devops
docker build -t moviepick:local .
docker run --rm -p 127.0.0.1:8000:8000 -e DEBUG=True moviepick:local
```

## Docker Compose

Build and start the application:

```bash
docker compose up -d --build
```

Open the application:

http://localhost:8000

Database migrations and sample movie data are loaded automatically.

View running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f
```

Stop the application:

```bash
docker compose down
```

The application uses an internal SQLite database.
Data is not persistent when the container is removed.


## Security Configuration

- Secret key configuration through environment variables
- Environment-based DEBUG configuration
- Restricted allowed hosts
- Localhost-only port binding
- Sensitive file exclusion using .gitignore and .dockerignore
- Local database excluded from the distributed image

## DevOps Skills Practiced

- Docker image creation
- Container lifecycle management
- Docker Compose configuration
- Environment variable management
- Port mapping
- Volume mounting
- Automated database initialization
- Docker Hub push and pull operations
- Container portability testing
- Git version control

## Project Status

Educational DevOps project.

The application uses SQLite and the Django development server.
It is intended for local demonstrations, not production deployment.

## Author

GitHub: https://github.com/znurgoc
