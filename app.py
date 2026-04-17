from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Prediction route
@app.route("/predict", methods=["POST"])
def predict():
    try:
        age = int(request.form["age"])
        salary = int(request.form["salary"])

        prediction = model.predict([[age, salary]])[0]

        if prediction == 1:
            result = "Customer is likely to BUY the loan"
        else:
            result = "Customer is NOT likely to buy the loan"

        return render_template("index.html", prediction_text=result)

    except:
        return render_template("index.html", prediction_text="Invalid input!")

# Run app
if __name__ == "__main__":
    app.run(debug=True)