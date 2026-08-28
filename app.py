from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Olá, mundo!"

@app.route("/nome")
def nome():
    return '<p>Vinicius</p>'

if __name__ == "__main__":
    app.run(debug=True)
