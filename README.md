# 💳Creditcard_Project

🔹 Project Overview

This project predicts whether a credit card customer is Good or Bad based on their financial and demographic data.

The prediction uses Logistic Regression after performing:

Missing value imputation

Outlier handling

Categorical encoding

Feature scaling

Data balancing using SMOTE

The project includes a Flask web application where users can enter customer details and get instant predictions.

📊 Dataset

Records: 150,002

Features: 18

Target: Good_Bad (Good = 1, Bad = 0)

Example features:

Feature	Type	Description
RevolvingUtilizationOfUnsecuredLines	Numeric	Customer's debt usage ratio
age	Numeric	Customer age
MonthlyIncome	Numeric	Customer's monthly income
NumberOfDependents	Numeric	Number of dependents
Gender, Region, Occupation, Education	Categorical	Customer demographics
Rented_OwnHouse	Categorical	Housing status
🛠️ Data Preprocessing

Missing Values: Imputed using random sampling.

Outliers: Log transformation + trimming technique.

Feature Selection: Constant & quasi-constant removal + hypothesis testing.

Categorical Encoding:

One-Hot: Gender, Region

Ordinal: Rented_OwnHouse, Occupation, Education

Balancing: SMOTE to handle class imbalance.

Scaling: StandardScaler (Z-score normalization).

✅ Model

Algorithm: Logistic Regression

Performance on Test Data:

Metric	Score
Accuracy	92%
Weighted F1-Score	0.90
Confusion Matrix	[[14, 1942], [450, 27594]]
🖥️ Web App Interface

The web app includes:

Predict Section: Enter customer details via form or dropdowns.

About Section: Explains the project purpose.

Contact Section: Developer info.

Sample Input Fields:

Field	Type	Example
Gender_Male	Dropdown	0 = Female, 1 = Male
Region_East	Dropdown	0 or 1
MonthlyIncome_replaced_log_trim	Numeric	5000
NumberOfOpenCreditLinesAndLoans_log_trim	Numeric	3

Prediction Result Example:

Good Customer
Bad Customer

🚀 Installation & Usage
1️⃣ Clone Repository
git clone https://github.com/<your-username>/credit-card-customer-prediction.git
cd credit-card-customer-prediction

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Run Flask App
python app.py


Open in browser: http://127.0.0.1:5000/

📁 File Structure
credit-card-customer-prediction/
│
├── app.py                 # Flask web app
├── Main.py                # Data loading & model training
├── credit_card.pkl        # Saved Logistic Regression model
├── standard_scalar.pkl    # Saved StandardScaler
├── log_code.py            # Logging setup
├── random_sample.py       # Random imputation
├── transformation.py      # Log transformation
├── trimming.py            # Outlier trimming
├── constant.py            # Feature selection
├── quasi_constant.py      # Quasi-constant removal
├── hypothesis_testing.py  # Feature selection based on stats
├── train_algo.py          # Common training functions
└── README.md

📈 Model Training Pipeline

Load and clean data

Handle missing values (MonthlyIncome, NumberOfDependents)

Apply log transformation + trim outliers

Feature selection (constant/quasi-constant/hypothesis testing)

Encode categorical variables

Merge numeric and categorical features

Balance dataset using SMOTE

Standardize features (Z-score)

Train Logistic Regression and save model

📬 Contact

Developer: Nagalakshmi Ragolu
Email: nagalakshmiragolu@gmail.com

LinkedIn: https://www.linkedin.com/in/ragolu-nagalakshmi-71587a22b

📜 License

This project is licensed under the MIT License – see LICENSE for details.
