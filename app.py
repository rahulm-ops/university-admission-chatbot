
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

   university_info = """
    University admission information:

    Departments include Computer Applications, Computer Science,
    Commerce, Mathematics, English and Business Administration.

    Courses include BCA, BSc, BCom, BA and MBA.

    BCA is an undergraduate course focused on computer
    applications and programming.

    BSc is an undergraduate science course.
    BCom is an undergraduate commerce course.
    MBA is a postgraduate management course.

    Course fees vary depending on the programme.
    Students should contact the admission office for exact fees.

    Undergraduate courses generally require completion
    of 12th standard. Eligibility may vary by course.

    Application process:
    1. Visit the university's official admission portal.
    2. Select the preferred course.
    3. Fill in the application form.
    4. Upload the required documents.
    5. Submit the application.
    6. Check the application status.

    For official contact details, visit the university website.
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=f"""
                You are a helpful University Admission Assistant.
                Use the following university information as reference.
                Answer the user's question clearly and accurately.
                Do not invent university-specific facts.
                If information is unavailable, say so.

                University information:
                {university_info}

                User question: {user_message}
                """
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
