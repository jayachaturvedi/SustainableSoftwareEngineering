# Practical: Containerising Research Software with Docker

## Introduction

In this practical, you will learn how to use Docker to package and run research software inside a container.

You will use the Pythagoras calculator developed during previous practicals. You will create a Docker image containing the Python environment and your application, then run the application inside a container.

You will also explore how Docker can make software easier to install, deploy, share and reproduce.


### Requirements

You will need:

- Your Pythagoras project from the previous practicals.
- Docker Desktop, or Docker Engine installed on Linux.
- A terminal.
- A text editor such as Visual Studio Code.

If you are using GitHub Codespaces, check whether Docker is available in your environment. Docker support depends on the Codespaces configuration. If Docker is unavailable, use your local computer or an instructor-provided environment.

Check that Docker is installed:

```bash
docker --version
```

Check that the Docker daemon is running:

```bash
docker info
```

If Docker is working, these commands should display information about your Docker installation.

If you plan to use Docker locally, make sure you have Docker Desktop installed - [Download here](https://www.docker.com/products/docker-desktop/)

To further test if it is working, you can type the following to pull and run a quick test image:

```bash
docker run hello-world
```

You will see a message "**Hello from Docker! This message shows that your installation appears to be working correctly.**" which confirms it all works.


---

## Part 1: Understand the project

You should have a project directory containing your Pythagoras application.

For this practical, we will use a simple Flask API that calculates the hypotenuse of a right-angled triangle.

Your project should eventually have the following structure:

```text
pythagoras-docker/
│
├── app.py
├── pythagoras.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── compose.yaml
```

If you already have the Flask application from the previous practical, you can reuse it.

If not, create the following files.

### Create `pythagoras.py`

```python
import math

def calculate_hypotenuse(side_a, side_b):
    if side_a <= 0 or side_b <= 0:
        raise ValueError("Side lengths must be positive")

    return math.sqrt(side_a ** 2 + side_b ** 2)
```

### Create `app.py`

```python
# Import the Flask tools needed to create the API and handle requests and responses
from flask import Flask, request, jsonify

# Import our Pythagoras calculation function from a separate Python file
from pythagoras import calculate_hypotenuse

# Create the Flask application
app = Flask(__name__)

# Define the homepage of the API
# Visiting the root URL (/) displays a simple message
@app.route("/")
def home():
    return "Pythagoras API is running"

# Create an API endpoint called /hypotenuse
# It accepts POST requests containing data about the two side lengths
@app.route("/hypotenuse", methods=["POST"])
def hypotenuse():

    # Check that the incoming request contains JSON data
    # Return an error with status code 415 if it does not
    if not request.is_json:
        return jsonify({"error": "Request body must be JSON"}), 415

    # Retrieve the JSON data from the request
    # silent=True prevents Flask from raising an error if the JSON is invalid
    data = request.get_json(silent=True)

    # Check that the received JSON data is an object (dictionary)
    # Return an error with status code 400 if it is not
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400

    # Check that both required side lengths have been provided
    if "side_a" not in data or "side_b" not in data:
        return jsonify({"error": "Both side_a and side_b are required"}), 400

    # Extract the two side lengths from the JSON data
    side_a = data["side_a"]
    side_b = data["side_b"]

    # Check that both side lengths are numbers
    # Booleans are excluded because Python treats True and False as integers
    if (
        isinstance(side_a, bool)
        or isinstance(side_b, bool)
        or not isinstance(side_a, (int, float))
        or not isinstance(side_b, (int, float))
    ):
        return jsonify({"error": "Side lengths must be numbers"}), 400

    # Check that both side lengths are positive
    if side_a <= 0 or side_b <= 0:
        return jsonify({"error": "Side lengths must be positive"}), 400

    # Call our calculation function to calculate the hypotenuse
    result = calculate_hypotenuse(side_a, side_b)

    # Convert the result into JSON and send it back to the user
    return jsonify({"hypotenuse": result})

# Only run the Flask application when this file is executed directly
if __name__ == "__main__":

    # Start the API:
    # host="0.0.0.0" makes it accessible outside the local machine,
    # which is important when running inside Docker or GitHub Codespaces.
    # port=5000 specifies the port on which the API will listen.
    app.run(host="0.0.0.0", port=5000)
```

Notice that the application listens on `0.0.0.0`, rather than `127.0.0.1`. This allows the application to accept connections from outside its own container.

### Create `requirements.txt`

Add the following dependency:

```text
Flask
```

This file lists the external Python packages needed by the application.

### Test the application locally

Create and activate a virtual environment if you have not already done so.

Install Flask:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

You should see Flask report that it is running on port 5000.

Open a browser and visit:

`http://localhost:5000`

You should see:

`Pythagoras API is running`

Stop the application using `Ctrl + C`.

---

## Part 2: Create a Dockerfile

A Dockerfile describes how Docker should build an image.

It contains instructions such as:

- Which base image to use.
- Where to put the application files.
- Which dependencies to install.
- Which command to run when the container starts.

Create a new file in your project directory called:

`Dockerfile`

Add the following instructions:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

### Understand the Dockerfile

Research what each instruction does.

| Instruction | Purpose |
|---|---|
| `FROM` | Selects the base image |
| `WORKDIR` | Sets the working directory inside the container |
| `COPY` | Copies files into the image |
| `RUN` | Executes a command while building the image |
| `EXPOSE` | Documents the port used by the application |
| `CMD` | Specifies the default command when the container starts |

**Task:** Write a short explanation of why each of these instructions is needed.

---

## Part 3: Build a Docker image

Open a terminal in the directory containing your Dockerfile.

Build the image:

```bash
docker build -t pythagoras-api .
```

The command contains:

- `docker build`: asks Docker to build an image.
- `-t pythagoras-api`: gives the image a name.
- `.`: uses the current directory as the build context.

Docker will:

1. Read the Dockerfile.
2. Download the base Python image if necessary.
3. Create the working directory.
4. Install the Python dependencies.
5. Copy your application files.
6. Create the final image.

Check that the image has been created:

```bash
docker images
```

You should see an image called `pythagoras-api`.

### Questions

1. What is the difference between an image and a container?
2. Why does Docker use a base image?
3. What would happen if you removed the `RUN pip install` instruction?
4. Why is it useful to specify a Python version?

---

## Part 4: Run a Docker container

Create a container from your image:

```bash
docker run -d -p 5000:5000 --name pythagoras-container pythagoras-api
```

Understand the command:

| Option | Purpose |
|---|---|
| `-d` | Runs the container in the background |
| `-p 5000:5000` | Maps host port 5000 to container port 5000 |
| `--name` | Gives the container a memorable name |
| `pythagoras-api` | Identifies the image to use |

Open a browser and visit:

`http://localhost:5000`

You should see:

`Pythagoras API is running`

Your application is now running inside a Docker container.

If you get an error saying the port is already in use, this might be from the previous Flask API practical. You can either go to the terminal where this is running and hit Ctrl+C to end it, and try this. Or you can change the port here to 5001 as:

```bash
docker run -d -p 5001:5000 --name pythagoras-container pythagoras-api
```

If you get an error that the container name is already being used, this could be from the previous failed attempt. Try:

```bash
docker rm pythagoras-container
```
and then try it again.

### Test the API

You can use `curl` to send a request to the API:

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

If you are using Windows PowerShell, you may prefer to use `curl.exe` rather than the PowerShell alias `curl`.

### Inspect the container

List running containers:

```bash
docker ps
```

View all containers, including stopped ones:

```bash
docker ps -a
```

View the container logs:

```bash
docker logs pythagoras-container
```

Stop the container:

```bash
docker stop pythagoras-container
```

Start it again:

```bash
docker start pythagoras-container
```

Remove the container:

```bash
docker stop pythagoras-container
docker rm pythagoras-container
```

The image remains available even after the container is removed.

---

## Part 5: Create a `.dockerignore` file

Not every file in your project needs to be copied into a Docker image.

For example, you generally do not need to copy:

- Git history.
- Python cache files.
- Local virtual environments.
- Temporary files.

Create a file called:

`.dockerignore`

Add:

```text
.git
__pycache__
*.pyc
.venv
venv
.env
```

This tells Docker to exclude these files and directories from the build context.

**Task:** Explain why it is useful to avoid copying unnecessary files into a Docker image.

---

## Part 6: Use Docker Compose

So far, your application has been running in one container.

However, many research applications require several services.

For example:

- A Python API.
- A database.
- A web interface.

Docker Compose allows you to define and run multiple containers together.

Create a file called:

`compose.yaml`

Add the following:

```yaml
services:
  pythagoras:
    build: .
    container_name: pythagoras-api
    ports:
      - "5000:5000"
```

This defines one service called `pythagoras`.

Docker Compose will build the image from the Dockerfile and run the container.

Start the application:

```bash
docker compose up --build
```

The application will run in the foreground and display its logs.

Open:

`http://localhost:5000`

To stop the application, press `Ctrl + C`.

You can also start it in the background:

```bash
docker compose up -d --build
```

Check the running services:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs
```

Stop and remove the Compose containers:

```bash
docker compose down
```

### Questions

1. What problem does Docker Compose solve?
2. How might you use Compose to run a Python API and a database?
3. What is the difference between a Dockerfile and a Compose file?

---

## Part 7: Make your project more sustainable

A container helps package an application environment, but there are further steps you can take to improve sustainability.

Consider the following:

### Dependency management

Your `requirements.txt` currently contains:

```text
Flask
```

This does not specify an exact Flask version.

For a more reproducible environment, consider recording a tested version:

```text
Flask==3.1.2
```

Use the version you have actually tested.

### Base image management

Your Dockerfile uses:

```dockerfile
FROM python:3.12-slim
```

This identifies a Python version and image variant, but the image may change as updates are published.

For stronger reproducibility, consider pinning a specific image version or digest.

You should also plan how to apply security updates over time.

### Documentation

Update your README so that another researcher can understand how to build and run the application.

Include:

- What the software does.
- Requirements.
- How to build the Docker image.
- How to start the container.
- How to test the API.
- How to stop the container.

### Task

Update your README with instructions for running the Dockerised application.

---

## Part 8: Reflection – Docker and software sustainability

Answer the following questions:

1. How does Docker make it easier to install research software?
2. How does a Docker image help another researcher recreate the software environment?
3. What is the difference between a virtual machine and a container?
4. How could Docker help a system administrator move software to a new server?
5. How could containers support scalability?
6. Why should dependencies and base images be managed carefully?
7. Does using Docker guarantee that software will always be reproducible? Why or why not?
8. What might happen if the base image or external dependencies become unavailable?

### Final challenge

Imagine that you have developed a research application that analyses health data.

Another researcher wants to run your application five years from now.

Describe how you would use:

- Git and GitHub.
- A README file.
- A Dockerfile.
- A Docker image.
- Versioned dependencies.

to help that researcher install, understand and run your software.

### Key takeaway

Docker helps package software and its environment so that it can be deployed more consistently.

Combined with good coding practices, version control, testing and documentation, containers help make research software more portable, reproducible and sustainable.
