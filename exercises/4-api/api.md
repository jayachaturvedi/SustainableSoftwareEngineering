# Practical: Turn the Pythagoras Calculator into a Flask API

## Aim

In this practical, you will turn the Pythagoras calculation you have already written into a small web service using Flask.

Instead of asking a user to enter values directly into a Python program, the service will accept a request containing two side lengths, calculate the hypotenuse, and return the result.

This means that another application, even one written in a different programming language, can use your calculation without needing to import or run the Python code itself.

You will first create a working API, then improve it by handling invalid requests. There is also an optional extension where you can connect to your API using JavaScript.

## Overview

The practical is divided into three parts:

| Part | Activity | Priority |
|---|---|---|
| 1. Build the API | Set up Flask, create an endpoint and return a calculation result | Essential |
| 2. Improve the API | Validate input and handle errors | Further practice |
| 3. Connect another application | Use JavaScript to communicate with the API | Optional extension |

The main objective is to get your API working. You can then work through the additional activities if time allows.

---

# Part 1: Build the API

## 1. Set up your project

Create a project folder called `pythagoras-api`.

Your project will eventually look like this:

```text
pythagoras-api/
├── app.py
├── pythagoras.py
├── requirements.txt
└── test_api.py          # optional extension
```

Open the folder in VS Code or GitHub Codespaces.

### Create a virtual environment (recommended)

A virtual environment keeps the Python packages for this project separate from those used by other projects.

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

What do these commands do?

- `python3` or `py` runs Python.
- `-m venv` tells Python to use its built-in virtual environment tool.
- `.venv` is the name of the folder where the environment is created.
- The activation command switches your terminal to use that environment.

If activation is blocked by your system's PowerShell policy, you can use GitHub Codespaces or follow your institution's Python environment guidance.

### Install Flask

Create a file called `requirements.txt` and add:

```text
Flask
```

Install Flask using:

```bash
python -m pip install -r requirements.txt
```

You can check that Flask has installed using:

```bash
python -m pip show Flask
```

Flask is a lightweight Python framework that helps us create web applications and APIs.

## 2. Keep the calculation separate

You should already have a Pythagoras calculation from the previous practical.

For this activity, make sure your `pythagoras.py` file contains the following function:

```python
import math


def calculate_hypotenuse(side_a, side_b):
    if side_a <= 0 or side_b <= 0:
        raise ValueError("Side lengths must be positive")

    return math.sqrt(side_a**2 + side_b**2)
```

This function calculates the hypotenuse using the two shorter sides of a right-angled triangle.

For example:

```python
calculate_hypotenuse(3, 4)
```

Returns:

```text
5.0
```

**Why keep this function separate?**

The function only performs the calculation. It does not need to know anything about Flask, HTTP requests or JSON.

This separation makes the calculation easier to reuse, test and maintain.

## 3. Create a Flask application

Create a new file called `app.py`.

Add the following code:

```python
# Import the tools we need from Flask
from flask import Flask

# Import our Pythagoras calculation function
from pythagoras import calculate_hypotenuse

# Create a Flask application
app = Flask(__name__)


# Define the homepage route
@app.route("/")
def home():
    return "Pythagoras API is running"


# Check whether this file is being run directly
if __name__ == "__main__":

    # Start the Flask development server
    app.run(debug=True)
```

### Understanding the code

There are a few new things here:

- `Flask(__name__)` creates the Flask application.
- `@app.route("/")` connects the homepage URL to the `home()` function.
- `home()` is called when someone visits the homepage.
- `app.run()` starts the development server so that the application can receive requests.

A **route** connects a URL to a Python function. When someone visits that URL, Flask runs the associated function.

### Run the application

In your terminal, run:

```bash
python app.py
```

You should see Flask report that the application is running, usually at:

```text
http://127.0.0.1:5000
```

Open this address in your browser. On Codespaces, you should get a pop-up (bottom right) asking to open it in browser. This will be a different address.

You should see:

```text
Pythagoras API is running
```

Congratulations! You have created your first Flask application.

**Important:** Keep the terminal running while you use the API. To stop the server, press `Ctrl + C`.

### Using GitHub Codespaces

If you are using GitHub Codespaces:

1. Start your Flask application using `python app.py`.
2. Open the **Ports** tab in the bottom panel.
3. Find port `5000`.
4. Open the forwarded address in your browser.
5. If port 5000 does not appear, add it using the Ports panel.

Keep the server running while you complete the next sections.

## 4. Add an API endpoint

At the moment, our application only displays a message on its homepage.

We now want to add an endpoint that performs the Pythagoras calculation.

An **API endpoint** is a URL that another application can send a request to in order to access a particular function.

We will create the following endpoint:

```text
POST /hypotenuse
```

It will accept two side lengths as JSON data:

```json
{
    "side_a": 3,
    "side_b": 4
}
```

The API should return:

```json
{
    "hypotenuse": 5.0
}
```

### What is JSON?

JSON (JavaScript Object Notation) is a common format for exchanging data between applications.

It stores information using key-value pairs. For example:

```json
{
    "side_a": 3,
    "side_b": 4
}
```

Here, `side_a` and `side_b` are the keys, and `3` and `4` are their values.

JSON is widely used by web APIs because it is easy for different programming languages to read and generate.

### Your task: Create the endpoint

Update `app.py` to add a new route.

First, update your Flask import:

```python
from flask import Flask, request, jsonify
```

Then add the following route underneath your homepage route:

```python
@app.route("/hypotenuse", methods=["POST"])
def hypotenuse():

    # Read the JSON data sent by the client
    data = request.get_json()

    # Get the two side lengths
    side_a = data.get("side_a")
    side_b = data.get("side_b")

    # Calculate the hypotenuse using our existing function
    result = calculate_hypotenuse(side_a, side_b)

    # Return the result as JSON
    return jsonify({"hypotenuse": result})
```

### Understanding the new code

- `@app.route("/hypotenuse", methods=["POST"])` creates an endpoint that accepts POST requests.
- `request.get_json()` reads the JSON data sent by the client.
- `data.get("side_a")` retrieves the value associated with `side_a`.
- `calculate_hypotenuse()` calls the function in `pythagoras.py`.
- `jsonify()` converts the result into a JSON response.

A **POST request** is an HTTP request commonly used to send data to a server.

We use POST here because the client needs to send the two side lengths to the API.

**Important:** Notice that we have not rewritten the Pythagoras calculation inside the Flask route. We are reusing the function from `pythagoras.py`.

### Your complete app.py should now look like this

```python
from flask import Flask, request, jsonify
from pythagoras import calculate_hypotenuse

app = Flask(__name__)


@app.route("/")
def home():
    return "Pythagoras API is running"


@app.route("/hypotenuse", methods=["POST"])
def hypotenuse():
    data = request.get_json()

    side_a = data.get("side_a")
    side_b = data.get("side_b")

    result = calculate_hypotenuse(side_a, side_b)

    return jsonify({"hypotenuse": result})


if __name__ == "__main__":
    app.run(debug=True)
```

Save the file.

If Flask is already running with `debug=True`, it should automatically reload when you save your changes. Otherwise, restart it using:

```bash
python app.py
```

---

## 5. Test your API

We now have an API endpoint, but how do we know that it works?

We can test it by sending an HTTP request containing our two side lengths.

We will use a command-line tool called `curl`.

`curl` allows us to send HTTP requests from the terminal without needing to create a separate application or webpage.

**Note for Windows users:**

If you are using Windows PowerShell, use `curl.exe` instead of `curl`.

PowerShell has its own command called `curl`, which is an alias for a different tool. Using `curl.exe` ensures that you run the actual curl program.

Also note the differences in command formatting:
- Use a backtick (`` ` ``) instead of `\` to continue a command onto another line.
- Escape double quotes in the JSON data using `\"`.

If you are using GitHub Codespaces or a Bash terminal in VS Code, use the macOS/Linux version instead.

### Send your first request

Keep Flask running in your first terminal.

Open a **second terminal** (make sure you are in the same project folder).

**macOS / Linux / GitHub Codespaces:**

```bash
curl -X POST http://127.0.0.1:5000/hypotenuse \
  -H "Content-Type: application/json" \
  -d '{"side_a": 3, "side_b": 4}'
```

**Windows PowerShell:**

```powershell
curl.exe -X POST http://127.0.0.1:5000/hypotenuse `
  -H "Content-Type: application/json" `
  -d '{\"side_a\": 3, \"side_b\": 4}'
```

You should receive:

```json
{
    "hypotenuse": 5.0
}
```

The order and spacing of the JSON response may differ.

If you are using GitHub Codespaces, replace `http://127.0.0.1:5000` with the forwarded URL for port 5000.

### What is happening?

When you run the command:

1. `curl` sends an HTTP POST request to your Flask application.
2. The request contains JSON data with two side lengths.
3. Flask receives the request.
4. The `/hypotenuse` route reads the values.
5. The route calls the Python calculation function.
6. Flask returns the result as JSON.

You have now created an API that can be used by another application!

### Try different values

Change the values in your `curl` command and see what happens.

For example:

**macOS / Linux / GitHub Codespaces:**

```bash
curl -X POST http://127.0.0.1:5000/hypotenuse \
  -H "Content-Type: application/json" \
  -d '{"side_a": 5, "side_b": 12}'
```

**Windows PowerShell:**


```powershell
curl.exe -X POST http://127.0.0.1:5000/hypotenuse `
  -H "Content-Type: application/json" `
  -d '{\"side_a\": 5, \"side_b\": 12}'
```

Expected result:

```json
{
    "hypotenuse": 13.0
}
```

Try a few more combinations.

**Checkpoint:** Before moving on, make sure that you can:

- Run your Flask application.
- Open its homepage in a browser.
- Send a POST request using `curl`.
- Receive the calculated hypotenuse as JSON.

If these steps work, you have completed the essential part of the practical.

---

# Part 2: Improve the API

## 6. Handle invalid requests

At the moment, our API assumes that the client always sends valid data.

But what happens if someone sends a request without one of the side lengths? What if they send text instead of a number?

A useful API should handle unexpected input and return a helpful error message rather than simply crashing.

This is an example of **failing gracefully**, one of the coding practices introduced earlier in the workshop.

### Your task: Improve the endpoint

Update your `/hypotenuse` route to handle these situations:

1. The request does not contain JSON.
2. One or both side lengths are missing.
3. A side length is not a number.
4. A side length is zero or negative.

### Useful HTTP status codes

An API uses HTTP status codes to communicate whether a request was successful.

| Status code | Meaning | When to use it |
|---|---|---|
| `200` | OK | The calculation succeeded |
| `400` | Bad Request | The client sent invalid or incomplete data |
| `415` | Unsupported Media Type | The request was not sent as JSON |

### Hints

You can check whether the request contains JSON using:

```python
if not request.is_json:
```

You can check whether both values have been supplied using:

```python
if "side_a" not in data or "side_b" not in data:
```

You can check whether a value is a number using:

```python
isinstance(side_a, (int, float))
```

Remember that Python treats `True` and `False` as a type of integer. For this practical, they should not be accepted as side lengths.

You can return an error message and a status code using:

```python
return jsonify({"error": "An explanatory message"}), 400
```

### Additional challenge

Try to make your error messages clear enough that someone using your API can understand what went wrong and how to fix it.

For example:

```json
{
    "error": "Both side_a and side_b are required"
}
```

### Test your error handling

Once you have improved your route, try the following requests.

| Request data | Expected outcome |
|---|---|
| `{"side_a": 3, "side_b": 4}` | Success; hypotenuse 5 |
| `{"side_a": 5, "side_b": 12}` | Success; hypotenuse 13 |
| `{"side_a": 0, "side_b": 4}` | Error: side lengths must be positive |
| `{"side_a": -3, "side_b": 4}` | Error: side lengths must be positive |
| `{"side_a": 3}` | Error: missing side |
| `{"side_a": "three", "side_b": 4}` | Error: values must be numbers |
| No JSON body | Error: JSON request required |

For example, to test a missing side, run:

**macOS / Linux / GitHub Codespaces:**

```bash
curl -X POST http://127.0.0.1:5000/hypotenuse \
  -H "Content-Type: application/json" \
  -d '{"side_a": 3}'
```

**Windows PowerShell:**


```powershell
curl.exe -X POST http://127.0.0.1:5000/hypotenuse `
  -H "Content-Type: application/json" `
  -d '{\"side_a\": 3}'
```

To test a non-numeric value:

**macOS / Linux / GitHub Codespaces:**

```bash
curl -X POST http://127.0.0.1:5000/hypotenuse \
  -H "Content-Type: application/json" \
  -d '{"side_a": "three", "side_b": 4}'
```

**Windows PowerShell:**

```powershell
curl.exe -X POST http://127.0.0.1:5000/hypotenuse `
  -H "Content-Type: application/json" `
  -d '{\"side_a\": \"three\", \"side_b\": 4}'
```


If you are using Codespaces, remember to use your forwarded port URL instead of `127.0.0.1`.

---

# Part 3: Optional extension

## 7. Use the API from JavaScript

Our API is written in Python, but it can be accessed by applications written in other programming languages.

This is one of the main advantages of service-based architecture.

In this extension, you will use JavaScript to send a request to your Python API.

### Create a JavaScript client

Create a new file called `client.js`.

Add the following code:

```javascript
// Define an asynchronous function to calculate the hypotenuse
async function calculateHypotenuse() {

    // Send an HTTP POST request to the Flask API
    const response = await fetch("http://127.0.0.1:5000/hypotenuse", {

        // Specify the HTTP request method
        method: "POST",

        // Tell the API that the data being sent is in JSON format
        headers: {
            "Content-Type": "application/json"
        },

        // Convert the two side lengths into a JSON string to send to the API
        body: JSON.stringify({
            side_a: 3,
            side_b: 4
        })
    });

    // Wait for the API response and convert the returned JSON into a JavaScript object
    const result = await response.json();

    // Display the result in the browser's developer console
    console.log(result);
}
```
For Codespaces, the fetch will direct to https://supreme-spork-vp7g6wqq64xwfvp7-5000.app.github.dev/hypotenuse (Your link might be different to this one)


### Understanding the JavaScript

- `fetch()` sends an HTTP request to the API.
- `method: "POST"` tells the API that we are sending a POST request.
- `headers` tells the server that we are sending JSON.
- `JSON.stringify()` converts the JavaScript object into JSON text.
- `await` waits for the response before continuing.
- `response.json()` reads the JSON response.
- `console.log()` displays the result.

The function is marked `async` because it performs an operation that takes time: communicating with another application over the network.

### Run the JavaScript in your browser

One simple way to test the JavaScript is through the browser's Developer Console.

1. Make sure your Flask application is running.
2. Open the Flask homepage in your browser.
3. Open the browser's Developer Tools.
4. Select the **Console** tab.
5. Copy the contents of `client.js` into the console and press Enter.
6. Enter the following command:

```javascript
calculateHypotenuse();
```

You should see the response:

```text
{hypotenuse: 5}
```

If you are using Codespaces, replace the URL in the JavaScript with the forwarded URL for port 5000.

### Important Consideration

The client is written in JavaScript, while the service is written in Python.

How can they communicate?

They use HTTP requests and JSON responses. The JavaScript application does not need to know how the Python calculation is implemented. It only needs to know how to send a request to the API and interpret the response.

This is the key idea behind interoperability.

## 8. Further extension: Create a webpage


So far, you have interacted with your calculator API using tools such as `curl`. In this extension, you will build a simple HTML interface that allows users to interact with your calculator through a web browser.

If you want to go further, create an `index.html` file containing a button that calls your JavaScript function.

You can then build a simple webpage that uses your Flask API to perform the calculation.

**Your task:**

Create a simple HTML page that:
- Provides two input fields for the numbers to be used in the calculation.
- Includes a button to submit the calculation.
- Displays the result returned by your calculator API on the page.
- Handles errors returned by the API and displays an appropriate message.

**Hints:**
- Create an `index.html` file for your interface.
- Use HTML forms and input elements to collect the user's numbers and operation.
- Use JavaScript's `fetch()` function to send a request to your API.
- Use the appropriate HTTP method and request format expected by your API.
- Convert the API response into a format that JavaScript can use.
- Update an element on the page to display the result.
- Remember to handle unsuccessful responses and network errors.

The goal is to separate the frontent (HTML, CSS and JavaScript) from the backend (your calculator API), with the frontend communicating with the backend over HTTP.

**Note:** If the webpage and Flask API are running on different origins (for example, different ports), the browser may block the request because of CORS (Cross-Origin Resource Sharing).

To allow this, install Flask-CORS:

```bash
python -m pip install flask-cors
```

Add it to `requirements.txt`:

```text
Flask
flask-cors
```

Then update the imports and application setup in `app.py`:

```python
from flask import Flask, request, jsonify
from flask_cors import CORS
from pythagoras import calculate_hypotenuse

app = Flask(__name__)
CORS(app)
```

`CORS(app)` allows cross-origin requests during this exercise. For a deployed application, you should restrict the permitted origins rather than allowing every origin.



---

# 9. Troubleshooting

Here are some common problems you might encounter.

| Problem | Possible cause | What to check |
|---|---|---|
| Flask does not start | Flask is not installed | Run `python -m pip install -r requirements.txt` |
| Address already in use | Another application is using port 5000 | Stop the other server or use a different port |
| Browser cannot connect | Flask is not running | Check the terminal where you started Flask |
| API returns 404 | Incorrect URL | Check that you are using `/hypotenuse` |
| API returns 405 | Incorrect HTTP method | Check that you are sending a POST request |
| API returns 400 | Invalid or incomplete input | Check the JSON values you sent |
| JavaScript reports `Failed to fetch` | Incorrect URL, unavailable API or browser security restrictions | Check the Flask server, URL and CORS configuration |
| JavaScript function is not recognised | The code has not been loaded into the console | Paste the function again and check its name |

If you are unsure whether the problem is with Flask or your request, try testing the API using `curl` first. This helps establish whether the API itself is working independently of the browser.

---

# 10. Reflection: Service-based architectures and sustainability

Once you have completed the practical, consider the following questions.

1. How is using an API different from downloading and importing a Python library?
2. Why can an API make software easier to use from another programming language?
3. What are the advantages of hosting a service remotely?
4. What might happen if the service becomes unavailable?
5. What responsibilities does the service developer have when changing an API that other people use?

### Sustainability benefits

Service-based architectures can contribute to software sustainability in several ways:

- **Interoperability:** Different programming languages and applications can communicate through a common interface.
- **Usability:** Users can access functionality without installing all the underlying software locally.
- **Reusability:** Multiple applications can use the same service rather than implementing the same functionality repeatedly.
- **Extensibility:** A service can be extended while maintaining a consistent interface for existing users.

However, services also introduce responsibilities. They need to be maintained, documented, monitored and kept available. Changes to an API can affect applications that depend on it.

A sustainable service therefore needs to be designed with its users and long-term maintenance in mind.

---

# 11. Useful commands

| Command | Purpose |
|---|---|
| `python -m venv .venv` | Create a virtual environment |
| `source .venv/bin/activate` | Activate the environment on macOS/Linux |
| `.venv\Scripts\Activate.ps1` | Activate the environment in Windows PowerShell |
| `python -m pip install -r requirements.txt` | Install project dependencies |
| `python -m pip show Flask` | Check Flask installation |
| `python app.py` | Start the Flask application |
| `curl` | Send an HTTP request from the terminal |
| `Ctrl + C` | Stop the Flask server |
| `deactivate` | Deactivate the virtual environment |

## Key takeaway

A service-based architecture exposes software functionality through a defined interface, such as an HTTP API.

Other applications can use that functionality without needing to know how the underlying software is written or implemented.

In this practical, you have taken an existing Python calculation, exposed it through a Flask API, and made it possible for other applications to use it.

This makes the software easier to reuse and integrate into different research workflows.
