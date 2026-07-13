from math import radians
import os
import numpy as np     # installed with matplotlib
import matplotlib.pyplot as plt
import pandas as pd

HOUSING_PATH = os.path.join(os.getcwd(),"housing.csv")
def load_housing_data(housing_path=HOUSING_PATH):
    return pd.read_csv(housing_path)

RFWEEK_PATH = os.path.join(os.getcwd(),"RPWeekData(1140430)_1.csv")
def load_RFWeekData_data(rfweek_path=RFWEEK_PATH):
    return pd.read_csv(rfweek_path)

def show_data():
    x = np.arange(0, radians(1800), radians(12))
    plt.plot(x, np.cos(x), 'b')
    #plt.show()
    housing=load_housing_data()
    #rfweek = load_RFWeekData_data()
    housing.hist(bins=50, figsize=(20,15))
    plt.show()
    print(housing.head())
    print(housing.describe())
    #print(rfweek.head())
    #print(rfweek.describe())
show_data()




