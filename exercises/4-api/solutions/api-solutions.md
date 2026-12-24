# Solutions: Pythagoras Flask API

## 1. Why Flask?

Flask is a good fit for this introductory exercise:

- It is lightweight and has a small amount of setup.
- Its route functions make the relationship between URL, HTTP method and Python function clear.
- It lets us focus on the request–response model without introducing a larger framework's additional concepts.
- It is widely used for small Python web applications and APIs.

FastAPI is also a strong option, especially when using type hints, automatic API documentation and asynchronous endpoints. Flask provides a simpler starting point for this practical.

This practical demonstrates how to connect a JavaScript application to a Python Pythagoras API using HTTP requests and JSON.

Applications written in different programming languages can communicate with one another through a service-based architecture. JavaScript does not need to know how the Pythagoras calculation works; it simply sends data to the Python API and receives the result.

There are two ways to run the JavaScript client:

1. Directly in the browser's Developer Console, without creating an HTML file.
2. Through a simple HTML webpage containing a button.

---

## 2. Project structure and dependencies

The basic project structure is:

```text
pythagoras-api/
├── app.py
├── pythagoras.py
└── requirements.txt
```

If you also create an HTML and JavaScript client, the structure becomes:

```text
pythagoras-api/
├── app.py
├── pythagoras.py
├── index.html
├── script.js
├── requirements.txt
└── .venv/
```

The files have the following purposes:

- `pythagoras.py` contains the mathematical calculation.
- `app.py` creates the Flask API.
- `index.html` provides a simple webpage with a button.
- `script.js` sends requests to the Flask API.
- `requirements.txt` lists the Python packages required by the project.
- `.venv/` contains the Python virtual environment.

### requirements.txt

The project uses Flask to create the API and Flask-CORS to allow browser-based JavaScript clients to communicate with it when they are running on different origins.

```text
Flask
flask-cors
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

---

## 3. Calculation module: pythagoras.py

The first step is to create a Python function that performs the mathematical calculation.

In `pythagoras.py`:

```python
import math


# Calculate the hypotenuse using Pythagoras' theorem
def calculate_hypotenuse(side_a, side_b):

    # Check that both side lengths are positive
    if side_a <= 0 or side_b <= 0:
        raise ValueError("Side lengths must be positive")

    # Calculate and return the hypotenuse
    return math.sqrt(side_a**2 + side_b**2)
```

This function takes two side lengths as arguments and returns the calculated hypotenuse.

For example:

```python
result = calculate_hypotenuse(3, 4)
print(result)
```

Expected output:

```text
5.0
```

The calculation is kept separate from the Flask application. This means the function can be reused by other parts of the software without needing to interact with the API.

---

## 4. Minimal Flask application: first version

Before creating the calculation endpoint, we can start with a minimal Flask application.

In `app.py`:

```python
# Import Flask
from flask import Flask

# Create a Flask application
app = Flask(__name__)


# Define the homepage route
@app.route("/")
def home():
    # Return a message when someone visits the homepage
    return "Pythagoras API is running"


# Start the Flask development server when this file is run directly
if __name__ == "__main__":
    app.run(debug=True)
```

Start the application:

```bash
python app.py
```

You should see something similar to:

```text
Running on http://127.0.0.1:5000
```

Open the following address in your browser:

```text
http://127.0.0.1:5000/
```

You should see:

```text
Pythagoras API is running
```

In GitHub Codespaces, open the forwarded port 5000 from the Ports panel instead of using the local address directly.

### Understanding the Flask code

- `Flask(__name__)` creates the application.
- `@app.route("/")` maps a URL path to a Python function.
- The function's return value becomes the HTTP response.
- `app.run()` starts the development server.
- `debug=True` enables automatic reloading and more detailed error messages during development. It should not be enabled for a publicly deployed production service.

---

## 5. Complete Flask API solution: app.py

The next step is to add an endpoint that accepts two side lengths, calculates the hypotenuse and returns the result as JSON.

The API also validates the incoming data and returns appropriate error messages if the request is invalid.

In `app.py`:

```python
# Import the tools we need from Flask
from flask import Flask, request, jsonify

# Import CORS to allow cross-origin requests
from flask_cors import CORS

# Import the Pythagoras calculation function from our other Python file
from pythagoras import calculate_hypotenuse


# Create a Flask application
app = Flask(__name__)

# Enable CORS so that browser-based JavaScript can communicate with the API
CORS(app)


# Define the homepage route
@app.route("/")
def home():
    # Send a simple message back to the user
    return "Pythagoras API is running"


# Define a route for calculating the hypotenuse
# This route accepts POST requests
@app.route("/hypotenuse", methods=["POST"])
def hypotenuse():

    # Check whether the request contains JSON data
    if not request.is_json:
        return jsonify({
            "error": "Request body must be JSON"
        }), 415

    # Retrieve the JSON data sent to the API
    # silent=True prevents Flask from raising an error if the JSON is invalid
    data = request.get_json(silent=True)

    # Check that the received data is a JSON object (dictionary)
    if not isinstance(data, dict):
        return jsonify({
            "error": "Request body must be a JSON object"
        }), 400

    # Check that both side lengths have been provided
    if "side_a" not in data or "side_b" not in data:
        return jsonify({
            "error": "Both side_a and side_b are required"
        }), 400

    # Extract the two side lengths from the JSON data
    side_a = data["side_a"]
    side_b = data["side_b"]

    # Check that both values are numbers
    # Booleans are explicitly rejected because bool is a subclass of int in Python
    if (
        isinstance(side_a, bool)
        or isinstance(side_b, bool)
        or not isinstance(side_a, (int, float))
        or not isinstance(side_b, (int, float))
    ):
        return jsonify({
            "error": "Side lengths must be numbers"
        }), 400

    # Check that both side lengths are greater than zero
    if side_a <= 0 or side_b <= 0:
        return jsonify({
            "error": "Side lengths must be positive"
        }), 400

    # Call the Pythagoras function to calculate the hypotenuse
    result = calculate_hypotenuse(side_a, side_b)

    # Send the calculated result back as JSON
    # Status code 200 means the request was successful
    return jsonify({
        "hypotenuse": result
    }), 200


# Check whether this Python file is being run directly
if __name__ == "__main__":

    # Start the Flask development server
    app.run(debug=True)
```

### Understanding the validation

The API performs several checks before attempting the calculation:

1. `request.is_json` checks that the client sent a JSON content type. Status code `415` indicates an unsupported media type.
2. `request.get_json(silent=True)` retrieves the JSON data without raising an exception for malformed JSON.
3. The dictionary check ensures the JSON body is an object containing key/value pairs.
4. The required-key check ensures that both `side_a` and `side_b` have been provided.
5. The type check rejects strings, arrays, objects and booleans.
6. The positive-value check ensures that both side lengths are greater than zero.
7. The calculation remains in `pythagoras.py`, separate from the HTTP handling.

### Understanding the HTTP status codes

| Status code | Meaning | When it is used |
|---|---|---|
| `200` | OK | The calculation was successful. |
| `400` | Bad Request | The supplied data is missing or invalid. |
| `415` | Unsupported Media Type | The request was not sent as JSON. |

---

## 6. Understanding CORS

CORS stands for **Cross-Origin Resource Sharing**.

Browsers apply security restrictions that control which websites and applications can communicate with other servers.

An origin consists of the protocol, hostname and port. For example:

- `http://127.0.0.1:5000`
- `http://127.0.0.1:8000`

These are different origins because they use different ports.

In this practical, the JavaScript client and Flask API may be running at different origins. For example:

- The HTML webpage may be opened directly from a file.
- Alternatively, the HTML webpage may be served on port `8000`.
- The Flask API may be running on port `5000`.

The browser can block communication between them unless the API allows the request.

### Enabling CORS in Flask

We use Flask-CORS to enable cross-origin requests.

First, install the package if it is not already installed:

```bash
pip install flask-cors
```

Then import it:

```python
from flask_cors import CORS
```

Enable it after creating the Flask application:

```python
app = Flask(__name__)
CORS(app)
```

The complete Flask application in section 5 already includes this configuration.

For this practical, allowing all origins is convenient. In a real application, CORS should be configured to allow only trusted origins.

**When is CORS needed?**

- Running JavaScript in the Developer Console of the Flask homepage: CORS is not normally needed because the webpage and API share the same origin.
- Opening `index.html` directly from your computer: the browser treats the file as a separate origin, usually `null`, so CORS is needed.
- Serving `index.html` through a separate local web server: CORS is needed because the webpage and Flask API use different ports.
- Using GitHub Codespaces: CORS may be needed when the webpage and API use different forwarded URLs or ports.

---

## 7. Testing the API using curl

Before connecting JavaScript, it is useful to test the API independently.

This helps confirm that Flask and the calculation function are working correctly.

Start the Flask server in one terminal:

```bash
python app.py
```

Keep it running.

Open a second terminal and send a POST request:

```bash
curl -X POST http://127.0.0.1:5000/hypotenuse \
  -H "Content-Type: application/json" \
  -d '{"side_a": 3, "side_b": 4}'
```

Expected response:

```json
{
    "hypotenuse": 5.0
}
```

Another example:

```bash
curl -X POST http://127.0.0.1:5000/hypotenuse \
  -H "Content-Type: application/json" \
  -d '{"side_a": 5, "side_b": 12}'
```

Expected response:

```json
{
    "hypotenuse": 13.0
}
```

JSON property order and whitespace are not significant.

---

## 8. Testing invalid requests

The API should also handle invalid input and return useful error messages.

### Missing value

```bash
curl -X POST http://127.0.0.1:5000/hypotenuse \
  -H "Content-Type: application/json" \
  -d '{"side_a": 3}'
```

Expected status code: `400`.

Expected response:

```json
{
    "error": "Both side_a and side_b are required"
}
```

### String instead of a number

```bash
curl -X POST http://127.0.0.1:5000/hypotenuse \
  -H "Content-Type: application/json" \
  -d '{"side_a": "three", "side_b": 4}'
```

Expected status code: `400`.

Expected response:

```json
{
    "error": "Side lengths must be numbers"
}
```

### Zero side

```bash
curl -X POST http://127.0.0.1:5000/hypotenuse \
  -H "Content-Type: application/json" \
  -d '{"side_a": 0, "side_b": 4}'
```

Expected status code: `400`.

Expected response:

```json
{
    "error": "Side lengths must be positive"
}
```

### No JSON content type

Send a request without the JSON content type.

Expected status code: `415`.

---

## 9. Optional: Build a webpage

### Extension Solution: Building an HTML Interface for the Pythagoras Calculator API

We can build a simple browser-based interface using HTML, CSS and JavaScript. The JavaScript `fetch()` API will communicate with our calculator backend.

The calculator takes two sides of a right-angled triangle (`a` and `b`) and returns the hypotenuse (`c`) using Pythagoras' theorem.

#### 1. Create the HTML interface

Create a file named `index.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pythagoras Calculator</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 450px;
            margin: 50px auto;
            padding: 20px;
        }

        input, button {
            width: 100%;
            padding: 10px;
            margin: 8px 0;
            box-sizing: border-box;
        }

        button {
            cursor: pointer;
        }

        #result {
            margin-top: 20px;
            font-weight: bold;
        }
    </style>
</head>

<body>
    <h1>Pythagoras Calculator</h1>

    <p>
        Enter the lengths of sides a and b to calculate
        the hypotenuse (side c).
    </p>

    <form id="calculatorForm">
        <label for="sideA">Side a:</label>
        <input
            type="number"
            id="sideA"
            step="any"
            min="0"
            placeholder="Enter side a"
            required
        >

        <label for="sideB">Side b:</label>
        <input
            type="number"
            id="sideB"
            step="any"
            min="0"
            placeholder="Enter side b"
            required
        >

        <button type="submit">Calculate side c</button>
    </form>

    <div id="result"></div>

    <script>
        // JavaScript will go here
    </script>
</body>
</html>
```

#### 2. Connect the frontend to the API

Inside the `script` element, add the following JavaScript:

```javascript
const form = document.getElementById("calculatorForm");
const resultDiv = document.getElementById("result");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const a = Number(document.getElementById("sideA").value);
    const b = Number(document.getElementById("sideB").value);

    resultDiv.textContent = "Calculating...";

    try {
        const response = await fetch(
            "http://localhost:5000/calculate",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    a: a,
                    b: b
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.error || "Unable to calculate the hypotenuse"
            );
        }

        resultDiv.textContent = "Side c = " + data.c;

    } catch (error) {
        resultDiv.textContent = "Error: " + error.message;
    }
});
```

**Important:** This example assumes that the calculator API:
- Runs at `http://localhost:5000`.
- Exposes a POST endpoint at `/calculate`.
- Accepts a JSON request containing `a` and `b`.
- Returns a JSON response containing `c`.

For example, a request might look like:

```json
{
    "a": 3,
    "b": 4
}
```

And the API response might look like:

```json
{
    "c": 5
}
```

Adjust the URL, endpoint and response field names to match the API implemented in the practical.

#### 3. Enable CORS if necessary

If the HTML page is served from a different origin (for example, a different port) from the API, the browser may block requests because of Cross-Origin Resource Sharing (CORS).

For a Flask API, install Flask-CORS:

```bash
pip install flask-cors
```

Add the following to your Flask application:

```python
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
```

This allows the browser-based frontend to communicate with the API from a different origin. In a production application, configure CORS to allow only trusted origins.

#### 4. Run and test the application

1. Start your calculator API:

```bash
python app.py
```

2. Open `index.html` in a browser, or serve it using a local development server.
3. Enter values for sides `a` and `b`.
4. Click **Calculate side c**.
5. Verify that the hypotenuse returned by the API appears on the page.

Test the following cases:

| Side a | Side b | Expected side c |
|---:|---:|---:|
| 3 | 4 | 5 |
| 5 | 12 | 13 |
| 6 | 8 | 10 |
| 1 | 1 | 1.4142 (approximately) |
| 0 | 4 | Depends on API validation |
| -3 | 4 | Should return a validation error |

Also test what happens when:
- The API is unavailable.
- Invalid input is provided.
- The API returns an error response.

#### 5. Understanding the architecture

The application now has two distinct components:

- **Frontend:** HTML, CSS and JavaScript provide the user interface and collect the side lengths.
- **Backend:** The calculator API receives HTTP requests, calculates the hypotenuse and returns a JSON response.

The communication flow is:

```text
User
  |
  v
HTML Interface
  |
  v
JavaScript (fetch)
  |
  | HTTP POST request (JSON)
  v
Pythagoras Calculator API
  |
  v
Calculate hypotenuse
  |
  v
JSON Response
  |
  v
JavaScript updates HTML
  |
  v
User sees side c
```

This demonstrates how an API can be consumed by a separate frontend application without implementing the calculation logic in the browser.


## 10. Optional: Automated API tests

Flask provides a built-in test client. It allows requests to be made against the application without manually starting the server.

Create a file called `test_api.py`:

```python
import unittest
from app import app


class TestPythagorasAPI(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_hypotenuse_success(self):
        response = self.client.post(
            "/hypotenuse",
            json={"side_a": 3, "side_b": 4}
        )

        self.assertEqual(response.status_code, 200)
        self.assertAlmostEqual(
            response.get_json()["hypotenuse"],
            5
        )

    def test_missing_side(self):
        response = self.client.post(
            "/hypotenuse",
            json={"side_a": 3}
        )

        self.assertEqual(response.status_code, 400)

    def test_zero_side(self):
        response = self.client.post(
            "/hypotenuse",
            json={"side_a": 0, "side_b": 4}
        )

        self.assertEqual(response
