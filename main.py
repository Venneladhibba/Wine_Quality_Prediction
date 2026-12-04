'''
 OOPS Code for Wine Quality Prediction
'''
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import sklearn
import sys
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,confusion_matrix,classification_report
from sklearn.neighbors import KNeighborsClassifier
import pickle
import flask
from flask import Flask,render_template,request
import warnings
warnings.filterwarnings("ignore")
app = Flask(__name__)
class Quality_Prediction:
    def __init__(self,path):
        try:
            self.df=pd.read_csv(path)
            self.df=self.df.drop(['Id'],axis=1)
            self.X = self.df.iloc[:, :-1]
            self.y = self.df.iloc[:, -1]
            self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(self.X, self.y, test_size=0.2, random_state=42)
        except Exception as e:
            er_ty,er_msg,er_line=sys.exc_info()
            print(f"Error in line no.{er_line} due to {er_ty} reason is {er_msg}")

    def training(self):
        try:
            self.reg=KNeighborsClassifier(n_neighbors=33)
            self.reg.fit(self.X_train,self.y_train)
            # Finding Training Accuracy and Loss
            self.train_predictions = self.reg.predict(self.X_train)
            print(f'confusion matrix :{confusion_matrix(self.y_train, self.train_predictions)}')
            print(f'training accuracy :{accuracy_score(self.y_train, self.train_predictions)}')
            print(f'classification report :{classification_report(self.y_train, self.train_predictions)}')
        except Exception as e:
            er_ty,er_msg,er_line=sys.exc_info()
            print(f"Error in line no.{er_line} due to {er_ty} reason is {er_msg}")

    def testing(self):
        try:
            # Finding Testing Accuracy and Loss
            self.test_predictions = self.reg.predict(self.X_test)
            print(f'confusion matrix :{confusion_matrix(self.y_test, self.test_predictions)}')
            print(f'testing accuracy :{accuracy_score(self.y_test, self.test_predictions)}')
            print(f'classification report :{classification_report(self.y_test, self.test_predictions)}')
        except Exception as e:
            er_ty, er_msg, er_line = sys.exc_info()
            print(f"Error in line no.{er_line} due to {er_ty} reason is {er_msg}")

    def model_saving(self):
        try:
            with open("Wine_Model.pkl", 'wb') as f:
                pickle.dump(self.reg,f)
            #Loading the model
            with open("Wine_Model.pkl", 'rb') as p:
                m=pickle.load(p)
            #checking the model
            result=m.predict([[7.4,0.700,0.00,1.9,0.076,11.0,34.0,0.99780,3.51,0.56,9.4]])[0]
            print(f'Prediction value after loading the model:{result}')

        except Exception as e:
            er_ty, er_msg, er_line = sys.exc_info()
            print(f"Error in line no.{er_line} due to {er_ty} reason is {er_msg}")

if __name__=="__main__":
    try:
        dataset_path="WineQT.csv"
        obj=Quality_Prediction(dataset_path)
        obj.training()
        obj.testing()
        obj.model_saving()
    except Exception as e:
        er_ty, er_msg, er_line = sys.exc_info()
        print(f"Error in line no.{er_line} due to {er_ty} reason is {er_msg}")