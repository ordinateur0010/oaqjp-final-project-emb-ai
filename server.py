''' Executing this function initiates the application of emotion
    detection to be executed over the Flask channel and deployed on
    localhost:5000.
'''
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route('/emotionDetector')
def emotion_analyzer():
    ''' This code receives the text from the HTML interface and 
        runs sentiment analysis over it using emotion_detector()
        function. The output returned shows the a dictionary of
        each emotion's value and the dominant emotion.
    '''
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
    ''' This function initiates the rendering of the main application
        page over the Flask channel
    '''
    return render_template('index.html')


if __name__ == '__main__':
    app.run(host = '0.0.0.0', port = 5000)
