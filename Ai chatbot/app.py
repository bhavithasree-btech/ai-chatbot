from flask import Flask, render_template, request, jsonify, redirect, session
from chatbot import get_response

app = Flask(__name__)

app.secret_key = "secret123"

@app.route("/")
def home():

    if "user" not in session:
        return redirect("/login")

    return render_template("index.html", user=session["user"])


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]

        if username.strip() == "":
            return render_template(
                "login.html",
                error="Please enter a username"
            )

        session["user"] = username

        return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect("/login")


@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json.get("message")

    bot_response = get_response(user_message)

    return jsonify({
        "response": bot_response
    })


if __name__ == "__main__":
    app.run(debug=True)