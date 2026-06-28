from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Greeting App</title>
    <style>
        body {
            font-family: Arial;
            margin: 40px;
            background-color: #f4f4f4;
        }

        .container {
            background: white;
            padding: 20px;
            border-radius: 10px;
            width: 350px;
            margin: auto;
            text-align: center;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }

        input {
            padding: 10px;
            width: 80%;
            margin-top: 10px;
        }

        button {
            padding: 10px 15px;
            margin-top: 15px;
            cursor: pointer;
        }

        h2 {
            color: #333;
        }
    </style>
</head>
<body>

<div class="container">
    <h2>Greeting Web App</h2>

    <form method="POST">
        <input type="text" name="username" placeholder="Enter your name" required>
        <br>
        <button type="submit">Greet Me</button>
    </form>

    {% if name %}
        <h3>Hello, {{ name }} 👋</h3>
    {% endif %}
</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    name = None

    if request.method == "POST":
        name = request.form.get("username")

    return render_template_string(HTML_PAGE, name=name)

if __name__ == "__main__":
    app.run(debug=True)



if 
