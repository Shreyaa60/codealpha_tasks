
from flask import Flask, render_template, request, jsonify
from deep_translator import MyMemoryTranslator

app = Flask(__name__)

# Supported Languages
LANGUAGES = {
    "en": "en-GB",
    "hi": "hi-IN",
    "mr": "mr-IN",
    "gu": "gu-IN",
    "fr": "fr-FR",
    "es": "es-ES",
    "de": "de-DE",
    "ja": "ja-JP",
    "ar": "ar-SA",
    "zh-CN": "zh-CN"
}


# Welcome Page
@app.route("/")
def welcome():
    return render_template("index.html")


# Translation Dashboard
@app.route("/home")
def dashboard():
    return render_template("home.html")


# Translation API
@app.route("/translate", methods=["POST"])
def translate():

    try:
        # Receive frontend data
        data = request.get_json(silent=True)

        if not data:
            return jsonify({
                "error": "Invalid request data."
            }), 400

        text = str(data.get("text", "")).strip()
        source_code = data.get("source", "en")
        target_code = data.get("target", "hi")

        # Check empty text
        if not text:
            return jsonify({
                "error": "Please enter some text."
            }), 400

        # Character limit
        if len(text) > 5000:
            return jsonify({
                "error": "Maximum 5000 characters allowed."
            }), 400

        # Check supported languages
        if source_code not in LANGUAGES or target_code not in LANGUAGES:
            return jsonify({
                "error": "Unsupported language selected."
            }), 400

        # Check same language
        if source_code == target_code:
            return jsonify({
                "error": "Please select different languages."
            }), 400

        # Create translator
        translator = MyMemoryTranslator(
            source=LANGUAGES[source_code],
            target=LANGUAGES[target_code]
        )

        # Translate text
        result = translator.translate(text)

        # Check translation result
        if not result or not str(result).strip():
            return jsonify({
                "error": "Translation service returned an empty result."
            }), 502

        print("Translation Successful:", result)

        return jsonify({
            "translated_text": result
        }), 200

    except Exception as error:

        print("Translation Error:", repr(error))

        return jsonify({
            "error": str(error)
        }), 502


if __name__ == "__main__":
    app.run(debug=True)
