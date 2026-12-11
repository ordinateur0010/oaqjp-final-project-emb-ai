from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route('/emotionDetector')
def emotion_analyzer():
    text_to_analyze = request.args.get('textToAnalyze')
    result = emotion_detector(text_to_analyze)

    if None in result.values():
        return 'Invalid input! Please try again.'

    return_str = (
    f"For the given statement, the system response is 'anger': {result['anger']}, "
    f"'disgust': {result['disgust']}, 'fear': {result['fear']}, 'joy': {result['joy']} "
    f"and 'sadness': {result['sadness']}. The dominant emotion is {result['dominant_emotion']}."
)

    return return_str


@app.route('/')
def render_index_page():
    return render_template('index.html')


if __name__ == '__main__':
    app.run(host = '0.0.0.0', port = 5000)