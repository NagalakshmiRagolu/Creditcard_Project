from flask import Flask, render_template_string, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model and scaler
with open("credit_card.pkl", "rb") as f:
    model = pickle.load(f)

with open("standard_scalar.pkl", "rb") as f:
    scaler = pickle.load(f)

html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Credit Card Customer Prediction</title>
  <style>
    * {margin:0; padding:0; box-sizing:border-box;}
    body {
      font-family: 'Poppins', sans-serif;
      background: linear-gradient(to right, #ffe6f0, #cce0ff);
      min-height: 100vh;
      display: flex; align-items: center; justify-content: center;
    }
    .container {
      background: white;
      padding: 30px 40px;
      border-radius: 15px;
      box-shadow: 0 10px 25px rgba(0,0,0,0.1);
      width: 90%;
      max-width: 600px;
      text-align: center;
    }
    h2 { margin-bottom: 15px; color: #ff3399; }
    nav a {
      margin: 0 10px;
      color: #ff3399;
      text-decoration: none;
      font-weight: bold;
    }
    nav a:hover { color: #cc0077; }
    .section { margin-top: 30px; padding: 20px; background: #f2f2f2; border-radius: 10px; }
    input, select {
      width: 90%;
      padding: 10px;
      border-radius: 8px;
      border: 1px solid #ccc;
      font-size: 16px;
      margin-bottom: 15px;
    }
    input:hover, select:hover { border-color: #ff3399; }
    button {
      background: #ff3399;
      color: white;
      border: none;
      padding: 12px 20px;
      font-size: 16px;
      border-radius: 8px;
      cursor: pointer;
    }
    button:hover { background: #cc0077; }
    .prediction { margin-top: 20px; font-size: 18px; font-weight: bold; color: #0066cc; }
  </style>
</head>
<body>
  <div class="container">
    <h2>💳 Credit Card Customer Prediction</h2>
    <nav>
      <a href="#predict">Predict</a>
      <a href="#about">About</a>
      <a href="#contact">Contact</a>
    </nav>

    <div id="predict" class="section">
      <p>Enter customer details to predict Good or Bad customer.</p>
      <form method="POST">
        <!-- Numeric Inputs -->
        <input type="number" step="any" name="NumberOfOpenCreditLinesAndLoans_log_trim" placeholder="NumberOfOpenCreditLinesAndLoans_log_trim" required>
        <input type="number" step="any" name="NumberRealEstateLoansOrLines_log_trim" placeholder="NumberRealEstateLoansOrLines_log_trim" required>
        <input type="number" step="any" name="MonthlyIncome_replaced_log_trim" placeholder="MonthlyIncome_replaced_log_trim" required>
        <input type="number" step="any" name="NumberOfDependents_replaced_log_trim" placeholder="NumberOfDependents_replaced_log_trim" required>

        <!-- Gender -->
        <select name="Gender_Male" required>
          <option value="">Select Gender</option>
          <option value="1">Male</option>
          <option value="0">Female</option>
        </select>

        <!-- Single Region Dropdown -->
        <select name="Region" required>
          <option value="">Select Region</option>
          <option value="East">East</option>
          <option value="North">North</option>
          <option value="South">South</option>
          <option value="West">West</option>
        </select>

        <!-- Rented/OwnHouse -->
        <select name="Rented_OwnHouse_con" required>
          <option value="">Select House Type</option>
          <option value="1">Own House</option>
          <option value="0">Rented</option>
        </select>

        <!-- Occupation -->
        <select name="Occupation_con" required>
          <option value="">Select Occupation</option>
          <option value="0">Non-officer</option>
          <option value="1">Officer1</option>
          <option value="2">Officer2</option>
          <option value="3">Officer3</option>
          <option value="4">Self_Emp</option>
        </select>

        <!-- Education -->
        <select name="Education_con" required>
          <option value="">Select Education</option>
          <option value="0">Graduate</option>
          <option value="1">Matric</option>
          <option value="2">PhD</option>
          <option value="3">Post-Grad</option>
          <option value="4">Professional</option>
        </select>

        <button type="submit">Predict</button>
      </form>
      {% if prediction %}
      <div class="prediction">{{ prediction }}</div>
      {% endif %}
    </div>

    <div id="about" class="section">
      <h3>About</h3>
      <p>This project predicts whether a customer is a good or bad credit card customer using Logistic Regression based on financial and demographic data.</p>
    </div>

    <div id="contact" class="section">
      <h3>Contact</h3>
      <p>Email: nagalakshmiragolu@gmail.com</p>
      <p>Phone: +91 7569580824</p>
    </div>
  </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    if request.method == "POST":
        try:
            # Collect numeric features
            features = [
                float(request.form["NumberOfOpenCreditLinesAndLoans_log_trim"]),
                float(request.form["NumberRealEstateLoansOrLines_log_trim"]),
                float(request.form["MonthlyIncome_replaced_log_trim"]),
                float(request.form["NumberOfDependents_replaced_log_trim"]),
                float(request.form["Gender_Male"]),
                float(request.form["Rented_OwnHouse_con"]),
                float(request.form["Occupation_con"]),
                float(request.form["Education_con"])
            ]

            # Handle Region one-hot encoding (East, North, South, West)
            region = request.form["Region"]
            region_map = {"East": [1,0,0,0], "North": [0,1,0,0], "South": [0,0,1,0], "West": [0,0,0,1]}
            features[5:5] = region_map.get(region, [0,0,0,0])  # insert region one-hot after Gender

            # Convert to numpy array
            features_array = np.array([features])

            # Scale features
            features_scaled = scaler.transform(features_array)

            # Make prediction
            pred = model.predict(features_scaled)[0]
            prediction = "Good Customer" if pred==1 else "Bad Customer"

        except Exception as e:
            prediction = f"Error: {str(e)}"

    return render_template_string(html_template, prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
