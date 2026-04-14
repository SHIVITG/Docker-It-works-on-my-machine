# Docker: Port Mapping with Nginx

This tutorial shows how to use Docker port mapping with an Nginx container and how to create a custom Nginx image.

## What you will learn

- How to run the official Nginx image with port mapping
- How to build a custom Nginx image
- How to access the web page in a browser

## Prerequisites

- Docker installed and running
- A terminal or command prompt

## Option 1: Run the official Nginx image with port mapping

1. Pull the Nginx image:

```bash
docker pull nginx:latest
```

2. Run Nginx with port mapping from host port `8080` to container port `80`:

```bash
docker run -d -p 8080:80 --name nginx-hello nginx:latest
```

3. Open your browser and visit:

```
http://localhost:8080
```

You should see the Nginx default welcome page.

4. Stop and remove the container when you are done:

```bash
docker stop nginx-hello
docker rm nginx-hello
```

## Option 2: Build a custom Nginx image with a static page

This example uses the local `index.html` file and a `Dockerfile`.

### Files in this folder

- `index.html` - sample web page
- `Dockerfile` - builds an Nginx image with the page

### Build the custom image

From this folder, run:

```bash
docker build -t nginx-custom .
```

### Run the custom container

```bash
docker run -d -p 8080:80 --name nginx-custom-app nginx-custom
```

### Open in browser

Visit:

```
http://localhost:8080
```

You should see the custom static page from `index.html`.

### Clean up

```bash
docker stop nginx-custom-app
docker rm nginx-custom-app
docker rmi nginx-custom
```

## Notes on port mapping

- `-p 8080:80` maps host port `8080` to container port `80`.
- You can change the left side to any available host port.
- Multiple containers can run on the same machine if they map to different host ports.
