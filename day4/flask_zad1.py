from flask import Flask

# pip install flask

app = Flask(__name__)


@app.route("/api/hello")
def hello():
    return {
        "message": "Witaj Świecie"
    }


if __name__ == "__main__":
    app.run(debug=True)
