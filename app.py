import os
from flask import Flask, render_template, request, jsonify
from assistant.llm import chat_llm
from assistant.memory import add_to_memory, get_memory
from assistant.tasks import handle_task

app = Flask(__name__, template_folder="data/templates")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"]

    # Task automation
    task = handle_task(user_input)
    if task:
        return jsonify({"response": task})

    # AI response
    response = chat_llm(user_input, get_memory())

    add_to_memory(user_input, response)

    return jsonify({"response": response})

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5001))
    print(f"🚀 OmniAI is starting on port {port}...")
    app.run(host="0.0.0.0", debug=True, port=port)