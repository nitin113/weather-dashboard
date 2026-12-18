from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    city = ""

    if request.method == "POST":
        city = request.form.get("city")

    return render_template("index.html", city=city)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
