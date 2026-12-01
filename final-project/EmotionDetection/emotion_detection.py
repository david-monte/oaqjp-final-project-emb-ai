import requests, json


def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    
    payload = { "raw_document": { "text": text_to_analyze } }  # Create a dictionary with the text to be analyzed
    
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}  # Set the headers required for the API request
    
    response = requests.post(url, json = payload, headers=header)  # Send a POST request to the API with the text and headers

    if response.status_code == 200:
        formatted_response = json.loads(response.text)

        emotions = formatted_response["emotionPredictions"][0]["emotion"]
        dominant_emotion = max(emotions, key=emotions.get)

    elif response.status_code == 400:
        emotions = {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None
            }
        dominant_emotion = None

    else:
        emotions = {}
        dominant_emotion = None

    return {"emotions": emotions, "dominant_emotion": dominant_emotion}