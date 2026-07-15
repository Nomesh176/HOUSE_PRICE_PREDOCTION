from flask import Flask, render_template, request, jsonify
import pickle

app = Flask(__name__)

# Load ML model
model = pickle.load(open("model.pkl", "rb"))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    area = float(request.form["area"])
    bedrooms = int(request.form["bedrooms"])
    bathrooms = int(request.form["bathrooms"])

    prediction = model.predict([[area, bedrooms, bathrooms]])

    price = round(prediction[0])

    return jsonify({
        "price": price
    })


if __name__ == "__main__":
    app.run(debug=True)