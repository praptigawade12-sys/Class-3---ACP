from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    weight = float(request.form["weight"])
    height = float(request.form["height"]) / 100  # convert cm to meters

    bmi = weight / (height * height)

    # BMI Category
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    result = f"BMI: {bmi:.1f} — {category}"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
