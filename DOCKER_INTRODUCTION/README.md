# Docker: Introduction and Hello World

This tutorial shows how to use Docker for the first time with the `hello-world` image.

## What you will learn

- What Docker is
- How to run a simple Docker container
- How to verify Docker is working

## Prerequisites

- Docker installed on your system
- Docker Desktop running on Windows/Mac/Linux, or Docker Engine on Linux
- A terminal or command prompt

## Step 1: Verify Docker is running

Open a terminal and run:

```bash
docker version
```

You should see client and server information. If Docker is not running, start Docker Desktop or the Docker service.

## Step 2: Pull the `hello-world` image

Docker images are the blueprints used to create containers.

```bash
docker pull hello-world
```

This downloads the image from Docker Hub.

## Step 3: Run the `hello-world` container

```bash
docker run hello-world
```

What happens:

- Docker checks if the image exists locally
- If it does not, Docker downloads it
- Docker creates a container from the image
- Docker runs the container and prints a message

## Expected output

You should see a message similar to:

```
Hello from Docker!
This message shows that your installation appears to be working correctly.
```

## Extra command: list containers

To see containers that have run recently:

```bash
docker ps -a
```

To remove the exited `hello-world` container:

```bash
docker rm <container-id>
```

## Notes

- `docker run` will automatically create and start a container.
- The `hello-world` container exits after printing its message.
- This is the simplest way to confirm Docker is working.
