
from flask import Flask, request, render_template_string
import redis
import os

app = Flask(__name__)

# Connect to Redis
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=6379,
    decode_responses=True
)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Love Calculator</title>
    <style>
        body {
            font-family: Arial;
            text-align: center;
            background: #ffe6eb;
            padding: 50px;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 15px;
            max-width: 450px;
            margin: auto;
        }
        input, button {
            padding: 12px;
            margin: 10px;
            width: 80%;
        }
        button {
            background: #e91e63;
            color: white;
            border: none;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>❤️ Love Calculator ❤️</h1>
        <p>Discover your love compatibility!</p>

        <form method="POST">
            <input name="name1" placeholder="Your name" required>
            <input name="name2" placeholder="Partner's name" required>
            <button type="submit">Calculate Love</button>
        </form>

        {% if result %}
            <h2>{{ result }}</h2>
        {% endif %}

        <p>Total calculations: {{ count }}</p>
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        name1 = request.form["name1"].strip()
        name2 = request.form["name2"].strip()

        if not name1 or not name2:
            result = "Please enter both names."
        else:
            score = sum(ord(c) for c in
                        (name1.lower() + name2.lower())) % 101

            result = f"{name1} and {name2}: {score}% compatibility!"

            redis_client.incr("total_calculations")
            redis_client.lpush(
                "love_history",
                f"{name1} + {name2}: {score}%"
            )

    count = redis_client.get("total_calculations") or "0"

    return render_template_string(
        HTML, result=result, count=count
    )

@app.route("/health")
def health():
    redis_client.ping()
    return {"status": "healthy", "redis": "connected"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
