from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)

# Function to analyze sentiment and emotion
def analyze_sentiment(text):
    analysis = TextBlob(text)

    polarity = analysis.sentiment.polarity
    subjectivity = analysis.sentiment.subjectivity

    # Default emotion
    emotion = "Neutral"

    # Emotion keyword mapping
    keywords = {
        "Happy": [
            "love", "great", "excellent", "good",
            "happy", "joy", "amazing", "awesome"
        ],

        "Sad": [
            "sad", "bad", "terrible", "awful",
            "disappointed", "dissatisfied"
        ],

        "Angry": [
            "angry", "mad", "furious", "annoyed",
            "hate", "worst", "disgusting",
            "dirty", "spoiled"
        ],

        "Surprised": [
            "surprised", "shocked", "astonished",
            "amazed"
        ],

        "Fearful": [
            "fear", "afraid", "scared", "worried"
        ]
    }

    # Detect emotion using keywords
    for emotion_label, words in keywords.items():
        if any(word in text.lower() for word in words):
            emotion = emotion_label
            break

    # Fallback using polarity
    if emotion == "Neutral":
        if polarity > 0.1:
            emotion = "Happy"
        elif polarity < -0.1:
            emotion = "Sad"

    return {
        "polarity": round(polarity, 2),
        "subjectivity": round(subjectivity, 2),
        "emotion": emotion
    }

# Home route
@app.route('/', methods=['GET', 'POST'])
def index():

    result = None

    if request.method == 'POST':

        text = request.form.get('text')

        if text and text.strip():

            result = analyze_sentiment(text)

        else:
            result = {
                "emotion": "No input detected",
                "polarity": 0,
                "subjectivity": 0
            }

    return render_template('index.html', result=result)

# Run Flask app
if __name__ == '__main__':
    app.run(debug=True)