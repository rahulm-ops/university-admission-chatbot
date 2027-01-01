
from flask import Flask, render_template, request, jsonify

import os
import time
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"].lower().strip()

    if any(word in user_message.split()for word in ["hello", "hi", "hey"]):
        reply = "Hello! Welcome to University Admission Chatbot. How can I help you?"

    elif "department" in user_message or "departments"in user_message:
        reply = (
            "Our university has departments such as Computer Applications, "
            "Computer Science, Commerce, Mathematics, English and Business Administration. "
            "Please check the official university website for confirmed departments."
        )
    elif "bca" in user_message:
        reply = "BCA is an undergraduate course focused on computer applications and programming."
        
    elif "bsc" in user_message:
        reply = "BSC is an undergraduate science course."
        
    elif "bcom" in user_message:
        reply = "BCOM is an undergraduate commerce course."

    elif "mba"  in user_message:
        reply = "MBA is a postgraduate commerce course."

    elif "course" in user_message:
        reply = "We offer courses such as BCA,BSC,BCOM,BA and MBA."

    elif "course" in user_message:
        reply = "We offer courses such as BCA, BSc, BCom, BA and MBA. Please check the official university website for available programs."

    elif "fee" in user_message or "fees" in user_message:
        reply = "Course fees vary depending on the program. Please contact the university admission office for exact fee details."

    elif "eligibility" in user_message or "qualification" in user_message:
        reply = "For undergraduate courses, students generally need to complete 12th standard. Eligibility may vary by course."

    elif "how to apply" in user_message or "application process" in user_message or "apply" in user_message:
        reply = (
            "To apply for admission:\n"
            "1. Visit the university's official admission portal.\n"
            "2. Select your preferred course.\n"
            "3. Fill in the application form.\n"
            "4. Upload the required documents.\n"
            "5. Submit the application.\n"
            "6. Check your application status."
        )
        
    elif "admission" in user_message and "contact" not in user_message:
        reply = "Admissions are based on the university's admission process. Please check the official admission portal for application details."

    elif "contact" in user_message or "phone" in user_message:
        reply = "Please visit the university's official website to find the admission office contact details."

    elif "thank" in user_message:
        reply = "You're welcome! Feel free to ask any other questions."

    else:
       for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=user_message
            )
            reply = response.text
            break

        except Exception as e:
            print(f"Gemini API error: {e}")

            if attempt < 2:
                time.sleep(2 ** attempt)
            else:
                reply = "AI service is busy. Please try again later."

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
