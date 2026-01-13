
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return 'Webhook up and running ✅'

@app.route('/webhook', methods=['POST'])
def webhook():
    req = request.get_json(silent=True, force=True) or {}
    query_result = req.get('queryResult', {})
    intent = query_result.get('intent', {}).get('displayName')
    parameters = query_result.get('parameters', {}) or {}

    size = parameters.get('PizzaSize')
    type_ = parameters.get('PizzaType')

    if intent == 'OrderPizza':
        if not size:
            response_text = "What size would you like? (small, medium, large)"
        elif not type_:
            response_text = "Great! Which type of pizza? (veg, non-veg)"
        else:
            response_text = f"Awesome! Your {size} {type_} pizza will be delivered soon."
    else:
        response_text = "Sorry, I didn’t understand that."

    return jsonify({'fulfillmentText': response_text})



if __name__ == '__main__':
    print("Registered routes:")
    print(app.url_map)  # This will show if / and /webhook are registered
    app.run(host='127.0.0.1', port=5050)


