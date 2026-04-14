# Docker Practice Activities

This folder contains hands-on tasks for students to practice Docker concepts.

## Instructions

1. Read each task carefully.
2. Complete the task in your own Docker environment.
3. Write down the commands you used and any observations.
4. If needed, refer to the tutorial folders for help.

## Tasks

### Task 1: Hello World Verification

- Run the Docker `hello-world` image.
- List the container after it runs.
- Remove the container.

Deliverables:
- Commands used
- Container ID of the `hello-world` run
- A short note explaining what the container printed

### Task 2: Nginx Port Mapping

- Use `docker run` to start an Nginx container that maps host port `8080` to container port `80`.
- Visit the page in your browser.
- Stop and remove the container.

Deliverables:
- `docker run` command used
- Browser URL visited
- Output of `docker ps -a` after the container is created

### Task 3: Custom Nginx Image

- Build a custom Nginx image using the `Dockerfile` in `DOCKER_PORT_MAPPING_NGINX`.
- Run the custom container with port mapping.
- Confirm it serves the local `index.html` page.

Deliverables:
- Build command
- Run command
- Screenshot or description of the page content loaded in the browser

### Task 4: Streamlit Docker Compose

- From `DOCKER_STREAMLIT_PYTHON`, run `docker-compose up --build`.
- Open the app at `http://localhost:8501`.
- Stop the service and bring it down.

Deliverables:
- Commands used
- Any changes you would make to the `docker-compose.yml` file to improve development workflow

### Task 5: Create Your Own Dockerfile

- Create a new folder named `docker-practice-app`.
- Add a simple Python script that prints a message.
- Write a Dockerfile to build and run it.
- Build and run the image.

Deliverables:
- Folder structure
- `Dockerfile` contents
- Run command and output

## Optional Challenge

- Update `DOCKER_STREAMLIT_PYTHON/app.py` to add one more input field.
- Rebuild the image and verify the change.
- Describe how Docker caching worked during rebuild.
