from flask import Flask, render_template, request
import re
import os
import PyPDF2

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

chat_history = []
document_sentences = []


# 🔹 Extract text from PDF and split into sentences
def extract_pdf_text(file_path):
    text = ""
    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            content = page.extract_text()
            if content:
                text += content + " "

    # Split into sentences
    sentences = text.split(".")
    return sentences


# 🔹 Preprocess text (tokenization)
def preprocess(text):
    text = text.lower()
    return re.findall(r'\w+', text)


# 🔹 Keyword-based best match search
def find_answer(question, sentences):
    stopwords = {"is", "the", "what", "a", "an", "of", "in", "on", "for", "to"}

    question_words = [w for w in preprocess(question) if w not in stopwords]

    best_match = ""
    max_score = 0

    for sentence in sentences:
        sentence_clean = sentence.strip()
        sentence_words = preprocess(sentence_clean)

        # Count matching words
        score = sum(word in sentence_words for word in question_words)

        if score > max_score:
            max_score = score
            best_match = sentence_clean

    if max_score > 0:
        return [best_match]

    return []


@app.route("/", methods=["GET", "POST"])
def home():
    global chat_history, document_sentences

    if request.method == "POST":

        # 📂 Handle PDF Upload
        file = request.files.get("pdf_file")

        if file and file.filename != "":
            path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(path)

            document_sentences = extract_pdf_text(path)

            chat_history.clear()
            chat_history.append(("bot", "✅ PDF uploaded successfully. Ask your questions now."))

        # 💬 Handle User Question
        question = request.form.get("question")

        if question:
            if not document_sentences:
                answer = ["⚠️ Please upload a PDF first."]
            else:
                answer = find_answer(question, document_sentences)

                if not answer:
                    answer = ["❌ No relevant information found in document."]

            chat_history.append(("user", question))
            chat_history.append(("bot", answer[0]))

    return render_template("index.html", chat_history=chat_history)


if __name__ == "__main__":
    app.run(debug=True)