from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/hello")
def hello():
    name = request.args.get("name", "Flask")
    age = request.args.get("umur", "20")
    return f"Hello, {escape(name)} and {escape(age)} years old!"

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/greet", methods=["POST"])
def great():
    user_name = request.form.get("nama_user")
    return f"<h1>Halo, {user_name}! Data berhasil dikirim via POST.</h1>"

if __name__ == "__main__":
    app.run(debug=True)
 