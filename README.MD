# Iris Flower Classification Dashboard

## Project Overview
This project is an interactive **Iris Flower Classification Dashboard** built using **Streamlit**. It predicts the species of Iris flowers based on user-provided sepal and petal measurements. The dashboard is designed with a futuristic UI that includes floating flowers, glowing particles, and dynamic animations.

The project includes:
- Pre-trained machine learning model (`iris_model.pkl`) and scaler (`scaler.pkl`)
- Interactive input panels for sepal and petal features
- Feature contribution chart with Plotly
- Animated flower visualizations behind the chart
- Blooming effect for predicted species

---

## Folder Structure

iris-flower-classification/
│
├── data/ # Contains dataset files if needed
├── app.py # Main Streamlit application
├── iris_model.pkl # Pre-trained Iris classification model
├── scaler.pkl # StandardScaler used for preprocessing
├── Iris.ipynb # Jupyter notebook with exploration and model training
├── style.css # Optional custom CSS for additional styling
├── requirements.txt # Required Python packages
└── README.md # Project documentation

yaml
Copy
Edit

---

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd iris-flower-classification
Create a virtual environment (optional but recommended):

bash
Copy
Edit
python -m venv venv
Activate the virtual environment:

Windows:

bash
Copy
Edit
venv\Scripts\activate
Linux / Mac:

bash
Copy
Edit
source venv/bin/activate
Install required packages:

bash
Copy
Edit
pip install -r requirements.txt
How to Run
Make sure all files (app.py, iris_model.pkl, scaler.pkl) are in the project folder.

Run the Streamlit app:

bash
Copy
Edit
streamlit run app.py
Open the URL displayed in the terminal (usually http://localhost:8501) in your browser.

Enter sepal and petal measurements and click Predict.

See the predicted Iris species along with animated flowers and feature importance chart.

Features
User Inputs: Interactive numeric inputs for sepal length, sepal width, petal length, and petal width.

Prediction: Shows predicted Iris species in a visually enhanced card.

Dynamic Animation:

Floating background flowers

Blooming effect for the predicted species

Floating petals and glowing particles

Feature Contribution Chart: Bar chart showing the influence of each feature on the prediction using Plotly.

Machine Learning Model
Model Type: Any pre-trained classifier compatible with Scikit-learn (e.g., RandomForestClassifier, SVC)

Features: sepal_length, sepal_width, petal_length, petal_width

Target: species (Iris-setosa, Iris-versicolor, Iris-virginica)

Data Scaling: StandardScaler (scaler.pkl)

Requirements
Python >= 3.8

Streamlit

Pandas

NumPy

Plotly

Scikit-learn

Joblib

All dependencies are listed in requirements.txt.

Notes
Ensure the iris_model.pkl and scaler.pkl files are compatible with the version of Scikit-learn installed.

The style.css file is optional and can be customized to change the dashboard appearance.

The project is designed to be visually appealing for presentations and interactive demos.

Author
Developed by Shah Dev

Contact: [https://github.com/shahdev1408]