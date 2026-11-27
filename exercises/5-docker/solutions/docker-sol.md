# Instructor Solutions: Containerising Research Software with Docker

## Overview

This document provides suggested answers and completed files for the Docker practical.

The practical uses a Flask-based Pythagoras API.

The main concepts tounderstand are:

- Dockerfiles define how images are built.
- Images package application code and its environment.
- Containers are running instances of images.
- Port mapping allows applications inside containers to be accessed from the host.
- Docker Compose defines and runs multi-container applications.
- Containers can support portability, reproducibility and scalability.

---

## Part 1: Project structure

The completed project should have this structure:

```text
pythagoras-docker/
│
├── app.py
├── pythagoras.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── compose.yaml
└── README.md
```

### `pythagoras.py`

```python
import math

def calculate_hypotenuse(side_a, side_b):
    if side_a <= 0 or side_b <= 0:
        raise ValueError("Side lengths must be positive")

    return math.sqrt(side_a ** 2 + side_b ** 2)
```

### `app.py`

```python
from flask import Flask, request, jsonify
from pythagoras import calculate_hypotenuse

app = Flask(__name__)

@app.route("/")
def home():
    return "Pythagoras API is running"

@app.route("/hypotenuse", methods=["POST"])
def hypotenuse():
    if not request.is_json:
        return jsonify({"error": "Request body must be JSON"}), 415

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400

    if "side_a" not in data or "side_b" not in data:
        return jsonify({"error": "Both side_a and side_b are required"}), 400

    side_a = data["side_a"]
    side_b = data["side_b"]

    if (
        isinstance(side_a, bool)
        or isinstance(side_b, bool)
        or not isinstance(side_a, (int, float))
        or not isinstance(side_b, (int, float))
    ):
        return jsonify({"error": "Side lengths must be numbers"}), 400

    if side_a <= 0 or side_b <= 0:
        return jsonify({"error": "Side lengths must be positive"}), 400

    result = calculate_hypotenuse(side_a, side_b)

    return jsonify({"hypotenuse": result})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

### `requirements.txt`

```text
Flask==3.1.2
```

The version shown is an example of pinning a dependency. In a real practical, use a version that has been tested and is compatible with the Python environment.

---

## Part 2: Dockerfile solution

### Completed `Dockerfile`

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

### Explanation of each instruction

| Instruction | Explanation |
|---|---|
| `FROM python:3.12-slim` | Uses a Python 3.12 base image with a relatively small Linux environment. |
| `WORKDIR /app` | Creates and sets the working directory inside the image. |
| `COPY requirements.txt .` | Copies the dependency list into the image. |
| `RUN pip install ...` | Installs the Python dependencies while building the image. |
| `COPY . .` | Copies the remaining project files into the image. |
| `EXPOSE 5000` | Documents that the application uses port 5000. |
| `CMD ["python", "app.py"]` | Defines the default command when a container starts. |

### Why copy `requirements.txt` separately?

This is a useful Docker optimisation.

Docker caches image build layers. If the dependency list has not changed, Docker may reuse the layer that installed the dependencies.

If the application code changes but the dependencies remain the same, Docker may not need to reinstall the packages.

This can make subsequent builds faster.

### Important distinction

`EXPOSE 5000` does not publish the port to the host.

The port must still be mapped when the container is run, for example:

```bash
docker run -p 5000:5000 pythagoras-api
```

---

## Part 3: Build the Docker image

Build:

```bash
docker build -t pythagoras-api .
```

Expected outcome:

- Docker reads the Dockerfile.
- Docker downloads the base image if required.
- Docker creates the `/app` working directory.
- Docker installs Flask.
- Docker copies the application files.
- Docker creates an image called `pythagoras-api`.

Check the image:

```bash
docker images
```

The output will vary, but should include an entry similar to:

```text
REPOSITORY       TAG       IMAGE ID       CREATED          SIZE
pythagoras-api   latest    ...            ...              ...
```

The image ID and size will depend on the environment and build.

### Answers

**1. What is the difference between an image and a container?**

An image is a packaged template containing the application and its environment. A container is a running instance created from an image.

**2. Why does Docker use a base image?**

A base image provides the starting environment for the application. For example, a Python base image provides a Python installation so that the application can execute Python code.

**3. What happens if the `RUN pip install` instruction is removed?**

Flask will not be installed in the image unless it is already available through another layer or mechanism. The application will likely fail when it tries to import Flask.

**4. Why specify a Python version?**

It helps control the Python environment used by the application and reduces differences between development and deployment.

---

## Part 4: Run the container

Run:

```bash
docker run -d -p 5000:5000 --name pythagoras-container pythagoras-api
```

Check that the container is running:

```bash
docker ps
```

Expected output should contain an entry similar to:

```text
CONTAINER ID   IMAGE            COMMAND             STATUS
...            pythagoras-api   "python app.py"     Up ...
```

Visit:

`http://localhost:5000`

Expected response:

```text
Pythagoras API is running
```

### Test the API

Run:

```bash
curl -X POST http://localhost:5000/hypotenuse \
-H "Content-Type: application/json" \
-d '{"side_a": 3, "side_b": 4}'
```

Expected response:

```json
{
  "hypotenuse": 5.0
}
```

### Other useful commands

View logs:

```bash
docker logs pythagoras-container
```

Stop:

```bash
docker stop pythagoras-container
```

Restart:

```bash
docker start pythagoras-container
```

Remove:

```bash
docker rm -f pythagoras-container
```

### Port mapping

The command:

```bash
-p 5000:5000
```

maps port 5000 on the host machine to port 5000 inside the container.

The Flask application listens on port 5000 inside the container. Port mapping makes it accessible through the host machine's port 5000.

Without port mapping, the application may be running inside the container but will not be accessible through the host's `localhost:5000` address.

---

## Part 5: `.dockerignore` solution

### Completed `.dockerignore`

```text
.git
__pycache__
*.pyc
.venv
venv
.env
```

### Explanation

The `.dockerignore` file prevents unnecessary files from being included in the Docker build context.

Benefits include:

- Smaller build contexts.
- Faster builds.
- Less unnecessary content in the image.
- Reduced risk of accidentally including sensitive local files.

The `.env` entry is particularly important because environment files may contain passwords, API keys or other secrets.

Students should understand that `.dockerignore` does not automatically make an application secure. Secrets should not be copied into images or committed to source control.

---

## Part 6: Docker Compose solution

### Completed `compose.yaml`

```yaml
services:
  pythagoras:
    build: .
    container_name: pythagoras-api
    ports:
      - "5000:5000"
```

Start the service:

```bash
docker compose up --build
```

Start in the background:

```bash
docker compose up -d --build
```

Check status:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs
```

Stop and remove the containers:

```bash
docker compose down
```

### Answers

**1. What problem does Docker Compose solve?**

Docker Compose makes it easier to define and manage applications consisting of multiple containers. Rather than running several separate Docker commands, the services can be described in a single YAML file.

**2. How could Compose run a Python API and database?**

A Compose file could define two services:

- A Python service containing the API.
- A database service containing a database such as PostgreSQL.

The services can communicate over a Docker network created by Compose.

**3. What is the difference between a Dockerfile and a Compose file?**

A Dockerfile describes how to build an image.

A Compose file describes the services that make up an application and how they should run together.

---

## Part 7: Improving reproducibility and sustainability

### Pinning dependencies

Instead of:

```text
Flask
```

Use a tested version:

```text
Flask==3.1.2
```

This helps avoid unexpected changes when installing dependencies at a later date.

For more complex projects, all direct and transitive dependencies should be managed carefully. A lock file or fully pinned dependency list can improve reproducibility.

### Pinning base images

The Dockerfile currently contains:

```dockerfile
FROM python:3.12-slim
```

This identifies a Python version and image variant, but the image can be updated over time.

For stronger reproducibility, use a specific image digest:

```dockerfile
FROM python:3.12-slim@sha256:YOUR_VERIFIED_DIGEST
```

The digest must be obtained from the actual image registry. Do not use a made-up digest.

A trade-off exists:

- Pinning a digest improves repeatability.
- Updating the digest is necessary to receive security and maintenance updates.

A sustainable workflow should document how images and dependencies are updated and tested.

---

## Part 8: Example README solution

A suitable README could look like this:

````markdown
# Pythagoras API

A small Flask API that calculates the hypotenuse of a right-angled triangle using Pythagoras' theorem.

## Requirements

- Docker
- Docker Compose (included with modern Docker installations)

## Build and run

Build and start the application:

```bash
docker compose up --build
```

The API will be available at:

http://localhost:5000

## Test the API

Send a POST request:

```bash
curl -X POST http://localhost:5000/hypotenuse \
-H "Content-Type: application/json" \
-d '{"side_a": 3, "side_b": 4}'
```

Expected response:

```json
{
  "hypotenuse": 5.0
}
```

## Stop the application

```bash
docker compose down
```

## Project structure

- `app.py`: Flask API.
- `pythagoras.py`: Pythagoras calculation.
- `requirements.txt`: Python dependencies.
- `Dockerfile`: Instructions for building the Docker image.
- `compose.yaml`: Docker Compose configuration.

## Purpose

This project is a teaching example demonstrating how research software can be packaged and deployed using Docker.
````

### What makes this README useful?

It explains:

- The purpose of the software.
- What is required to run it.
- How to start it.
- How to test it.
- How to stop it.
- What the project files do.

Another researcher should be able to follow these instructions without needing to ask the original developer how to run the application.

---

## Part 9: Sustainability reflection

**1. How does Docker make it easier to install research software?**

Docker packages the application and its dependencies into an image. Instead of manually installing every component, another researcher can use the image to create a running container.

**2. How does a Docker image help another researcher recreate the environment?**

The image records the software environment used to run the application, including its base image, dependencies and application files. The researcher can use that image to create a container with the same packaged environment.

**3. What is the difference between a virtual machine and a container?**

A virtual machine runs a guest operating system on virtualised hardware. A container shares the host operating system kernel and isolates application processes and resources.

**4. How could Docker help a system administrator move software to a new server?**

The administrator can make the image available on the new server and create a container from it, rather than repeating the entire installation process manually.

**5. How could containers support scalability?**

Multiple instances of a container can be run to handle increased demand. Container orchestration tools can help manage these instances and distribute workloads.

**6. Why should dependencies and base images be managed carefully?**

Uncontrolled dependency updates can change application behaviour. Old dependencies and images may also contain security vulnerabilities or become unavailable.

**7. Does Docker guarantee that software will always be reproducible?**

No. Docker helps preserve the software environment, but reproducibility also depends on data, external services, configuration, dependency availability, hardware and other environmental factors.

**8. What might happen if the base image or external dependencies become unavailable?**

It may become difficult or impossible to rebuild the application from scratch. Keeping archived images, recording versions, documenting dependencies and maintaining source code can reduce this risk.

---

## Part 10: Final challenge

Imagine that a researcher wants to run a health data analysis application five years from now.

A sustainable approach would include:

### Git and GitHub

- Store the application source code in a version-controlled repository.
- Record changes using meaningful commits.
- Use releases or tags to identify important software versions.
- Preserve the history of development.

### README documentation

- Explain the purpose of the software.
- Document how to install and run it.
- Explain required data formats and inputs.
- Include example commands and expected outputs.
- Describe known limitations.

### Dockerfile

- Specify a suitable base image.
- Define the working directory.
- Install the required dependencies.
- Copy the application into the image.
- Specify how the application should start.

### Docker image

- Build and test an image for a particular release.
- Store the image in an appropriate registry.
- Keep a record of the image version or digest.
- Archive important images where appropriate.

### Versioned dependencies

- Record the versions of Python and external packages.
- Test updates before adopting them.
- Document the dependency management process.

### Additional considerations

Docker alone is not sufficient to guarantee reproducibility five years later.

The researcher should also consider:

- Preserving access to the original data or appropriate example data.
- Recording analysis parameters and configuration.
- Documenting external services.
- Keeping backups of source code and images.
- Maintaining security updates.
- Considering licensing and data protection requirements.

---


### Optional extension activities

For those who finish early:

1. Change the API to expose another calculation, such as triangle area.
2. Rebuild the Docker image and test the new endpoint.
3. Add a second service to the Compose file.
4. Explore how Docker volumes can preserve data beyond a container's lifetime.
5. Investigate how a container image can be pushed to Docker Hub.
6. Investigate how Kubernetes can manage multiple container instances.

### Key message

Docker is not simply a way of making software easier to run.

It provides a way to record and distribute the environment in which software operates.

This is important for research software because the environment can be just as important as the source code when someone wants to reproduce an experiment, verify a result or reuse a research tool.

Containers complement the other sustainability techniques covered in this course:

- Good coding practices make software maintainable.
- Version control preserves its development history.
- Testing provides confidence that it works.
- Service-based architectures support interoperability.
- Container technologies help preserve and deploy its operating environment.

Together, these techniques help research software remain useful beyond the lifetime of its original developer.
