
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"].lower()

    if "course" in user_message:
        reply = "We offer BCA, BSc, BCom, BA and MBA courses."

    elif "fee" in user_message:
        reply = "Course fees vary depending on the program. Please contact the university admission office."

    elif "eligibility" in user_message:
        reply = "Eligibility depends on the selected course. Students should have completed 12th standard for undergraduate courses."

    elif "admission" in user_message:
        reply = "Admissions are open! Please check the university admission portal for application details."

    elif "hello" in user_message or "hi" in user_message:
        reply = "Hello! Welcome to University Admission Chatbot. How can I help you?"

    else:
        reply = "Sorry, I don't have that information yet. Please ask about courses, fees, eligibility or admission."

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
