from flask import Flask, render_template, request, jsonify
from chat import get_response
from database import create_table, save_chat  # ✅ import DB functions

app = Flask(__name__)
create_table()  # ✅ run once when server starts

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    user_message = request.get_json().get("message")
    bot_response = get_response(user_message)

    save_chat(user_message, bot_response)  # ✅ store in SQLite
    return jsonify({"answer": bot_response})

if __name__ == "__main__":
    app.run(debug=True)
