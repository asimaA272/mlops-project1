from flask import Flask

app = Flask(__name__)

<<<<<<< HEAD
@app.route("/")
def home():
    return "<h1>Welcome Asima to this MLOPS Class.</h1>"
=======

@app.route("/")
def home():
    return "Welcome Nouman to this MLOPS Class."


@app.route("/health")
def health():
    return "OK", 200

>>>>>>> 40275ecb3e5cdf1f3379f279fca245d9584f8e4b

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
