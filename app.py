# app.py
from flask import Flask, request, jsonify
from transformers import pipeline

app = Flask(__name__)

# Initialize a pre-trained model for a simple task (e.g., sentiment analysis)
# For a real project, you would use a more complex model for intent recognition.
nlp_model = pipeline("sentiment-analysis")

@app.route('/query', methods=['POST'])
def process_query():
    data = request.json
    user_query = data.get('query')

    if not user_query:
        return jsonify({'response': 'Please enter a query.'}), 400

    # Process the query using the AI model
    # This is where your custom logic for database lookups would go.
    result = nlp_model(user_query)
    sentiment = result[0]['label']
    score = result[0]['score']

    response_text = f"Your query has a sentiment of: {sentiment} with a score of {score:.2f}"
    
    return jsonify({'response': response_text})

if __name__ == '__main__':
    app.run(debug=True)