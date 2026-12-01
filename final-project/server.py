"""Flask server for Emotion Detection application."""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector


#Initiate the flask app
app = Flask("Emotion Detection")

@app.route("/emotionDetector", methods=['GET'])
def emotion_detect():
    ''' This code receives the text from the HTML interface and 
        runs sentiment analysis over it using sentiment_analysis()
        function. The output returned shows the label and its confidence 
        score for the provided text.
    '''
    text_to_analyze = request.args.get("textToAnalyze")

    response = emotion_detector(text_to_analyze)
    emotions = response["emotions"]
    dominant_emotion = response["dominant_emotion"]

    if dominant_emotion is not None:
        formatted_emotions = ", ".join(f"'{k}': {v}" for k, v in emotions.items())
        formatted_response = (
            f'For the given statement, the system response is: {formatted_emotions}.' 
            f' The dominant emotion is {dominant_emotion}.'
            )
        return formatted_response
    return "Invalid Text! Please try again!"

@app.route("/")
def render_index_page():
    ''' This function initiates the rendering of the main application
        page over the Flask channel
    '''
    return render_template('index.html')


if __name__ == "__main__":
    #This functions executes the flask app and deploys it on localhost:5000
    app.run(host="0.0.0.0", port=5000, debug=True)
