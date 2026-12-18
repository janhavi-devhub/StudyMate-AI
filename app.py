from flask import Flask, render_template, request, jsonify
from pypdf import PdfReader
import os


app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


def extract_pdf(path):

    text = ""

    pdf = PdfReader(path)

    for page in pdf.pages:

        content = page.extract_text()

        if content:
            text += content

    return text[:1200]


def make_summary(text):

    return f"""
SUMMARY

{text[:500]}

IMPORTANT POINTS

• Read important concepts
• Revise definitions
• Focus on keywords
"""


def make_quiz(text):

    return """
1. Define the topic.

2. Explain working.

3. List advantages.

4. List applications.

5. Write short note.
"""


def make_flashcards(text):

    return """
Q: What is the topic?

A: Main concept

Q: Application?

A: Practical usage

Q: Important point?

A: Revision note
"""


@app.route("/")
def home():

    return render_template(
        "index.html"
    )


@app.route(
    "/generate",
    methods=["POST"]
)

def generate():

    try:

        file = request.files["pdf"]

        mode = request.form["mode"]

        path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        file.save(path)

        notes = extract_pdf(
            path
        )

        if mode == "summary":

            result = make_summary(
                notes
            )

        elif mode == "quiz":

            result = make_quiz(
                notes
            )

        else:

            result = make_flashcards(
                notes
            )

        return jsonify({

            "result":
            result

        })

    except Exception as e:

        return jsonify({

            "result":
            str(e)

        })


if __name__ == "__main__":

    app.run(
        debug=True
    )