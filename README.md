# 🍷 Wine Quality Prediction Using Machine Learning

## 📌 Project Overview

Wine Quality Prediction is a Machine Learning project that predicts the quality of wine based on its physicochemical properties.

The project uses the **Naive Bayes Classification algorithm** to predict wine quality based on different input features such as acidity, density, pH, sulphates, and alcohol content.

A web application is developed using **Flask**, where users can enter wine characteristics and get the predicted wine quality.

## 🎯 Project Objectives

- Predict wine quality using Machine Learning.
- Understand and analyze wine physicochemical properties.
- Implement the Naive Bayes classification algorithm.
- Evaluate model performance using classification metrics.
- Develop a user-friendly web application using Flask.

## 📊 Dataset Information

**Dataset Name:** WineQT.csv

The dataset contains information about different wine characteristics.

The dataset includes the following input features:

| Feature | Description |
|---|---|
| Fixed Acidity | Amount of fixed acids in wine |
| Volatile Acidity | Amount of volatile acids |
| Citric Acid | Citric acid content |
| Residual Sugar | Amount of residual sugar |
| Chlorides | Salt content |
| Free Sulfur Dioxide | Free sulfur dioxide content |
| Total Sulfur Dioxide | Total sulfur dioxide content |
| Density | Density of wine |
| pH | Acidity or alkalinity level |
| Sulphates | Sulphate content |
| Alcohol | Alcohol percentage |

**Target Variable:** Quality

The `Id` column is removed before training the model.

## 🤖 Machine Learning Algorithm

**Naive Bayes Classifier**

Naive Bayes is a supervised Machine Learning algorithm used for classification problems.

In this project:
- The dataset is divided into training and testing sets.
- 80% of the data is used for training.
- 20% of the data is used for testing.
- The number of neighbors is set to 33.
- The trained model is evaluated using accuracy score, confusion matrix, and classification report.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Flask
- HTML
- CSS
- Pickle
- GitHub

## 📁 Project Structure

```text
Wine-Quality-Prediction/
│
├── app.py
├── main.py
├── WineQT.csv
├── Wine_Model.pkl
├── requirements.txt
├── Procfile
│
└── templates/
    └── index.html
```

## ⚙️ Installation Steps

**Step 1: Clone the repository**

```bash
git clone https://github.com/Venneladhibba/Wine_Quality_Prediction
```

**Step 2: Navigate to the project folder**

```bash
cd Wine-Quality-Prediction
```

**Step 3: Install the required packages**

```bash
pip install -r requirements.txt
```

## 🧠 Model Training Process

The machine learning model is trained using `main.py`.

The following steps are performed:

1. Load the WineQT.csv dataset using Pandas.
2. Remove the unnecessary Id column.
3. Separate input features (X) and target variable (y).
4. Split the dataset into training and testing sets.
5. Create a Naive Bayes classification model with 33 neighbors.
6. Train the model using training data.
7. Evaluate the model using testing data.
8. Save the trained model as a pickle file named `Wine_Model.pkl`.

**Run the training file:**

```bash
python main.py
```

## 🌐 Running the Flask Application

The Flask application is developed in `app.py`.

It loads the saved machine learning model and accepts user inputs through the HTML form.

The application predicts wine quality and displays the result on the webpage.

**Run the application:**

```bash
python app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:5000/
```

## 📈 Model Evaluation

The model performance is evaluated using:

- Accuracy Score
- Confusion Matrix
- Classification Report
- Precision
- Recall
- F1-Score

The training and testing evaluation results are displayed when `main.py` is executed.

## 🚀 Deployment

The Flask application can be deployed using a cloud hosting platform such as Render.

Deployment requirements:

- GitHub repository connected to the hosting platform.
- Required Python packages listed in `requirements.txt`.
- `app.py` configured as the Flask application entry point.
- `Wine_Model.pkl` included in the repository or otherwise made available to the application.
- Procfile configured with the appropriate production server command.

## 📌 Future Improvements

- Apply feature scaling to improve KNN performance.
- Experiment with different classification algorithms.
- Improve model accuracy through hyperparameter tuning.
- Enhance the web interface.
- Add visualizations for wine quality analysis.

## 👩‍💻 Author

**D.Suchithra Vennela**

Data Science Student

Skills: Python | Machine Learning | Flask | HTML | CSS

## ⭐ Conclusion

This project demonstrates how Machine Learning can be used to predict wine quality based on its physicochemical characteristics.

It combines a Naive Bayes classification model with a Flask web application to provide an interactive wine quality prediction system.
