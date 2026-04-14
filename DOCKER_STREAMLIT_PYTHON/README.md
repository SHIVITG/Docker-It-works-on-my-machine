# Docker: Streamlit Project with Dockerfile and Compose

This tutorial builds a small Streamlit app using Docker and `docker-compose`.

## What you will learn

- How to write a simple Streamlit app
- How to create a Dockerfile for Python/Streamlit
- How to use `docker-compose.yml` to run the app

## Prerequisites

- Docker installed and running
- `docker-compose` available (Docker Desktop includes it)
- A terminal or command prompt

## Files in this folder

- `app.py` - simple Streamlit application
- `requirements.txt` - Python dependencies
- `Dockerfile` - image build instructions
- `docker-compose.yml` - service definition for local development

## Step 1: Build the Docker image

From the `DOCKER_STREAMLIT_PYTHON` folder, run:

```bash
docker build -t streamlit-app .
```

## Step 2: Run the app with Docker Compose

```bash
docker-compose up --build
```

> This command reads `docker-compose.yml` and builds the image using the `build: .` section. That tells Docker Compose to run the same build steps from `Dockerfile` in the current folder.

Open your browser and visit:

```
http://localhost:8501
```

## How `docker-compose.yml` links with `docker build`

- `docker build -t streamlit-app .` explicitly builds the image from the current folder using `Dockerfile`.
- `docker-compose up --build` does the same thing automatically by reading the `build: .` instruction in `docker-compose.yml`.
- In this setup, `docker-compose.yml` tells Docker Compose to:
  - build the image from the current directory
  - create a service named `streamlit`
  - map host port `8501` to container port `8501`
  - mount the current folder to `/app` inside the container

So `docker-compose.yml` is the configuration file that references the Dockerfile build context, while `docker build` is the command that actually builds the image.

## Step 3: Stop the app

In the terminal, press `Ctrl+C`, then run:

```bash
docker-compose down
```

## Alternative: Run the image directly

```bash
docker run -p 8501:8501 --name streamlit-app streamlit-app
```

Then visit `http://localhost:8501`.

## Clean up

```bash
docker rm -f streamlit-app
docker rmi streamlit-app
```

## Notes

- The container exposes port `8501`, which is the default Streamlit port.
- `docker-compose.yml` makes it easy to start the app with one command.
- Change the app content in `app.py`, rebuild, and rerun to update.
