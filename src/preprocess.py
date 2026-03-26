import pandas as pd
from sklearn.preprocessing import StandardScaler


def load_data(path):
    data = pd.read_csv(path)
    return data


def preprocess_data(data):
    scaler = StandardScaler()
    data['Amount'] = scaler.fit_transform(data[['Amount']])
    data = data.drop(['Time'], axis=1)

    X = data.drop('Class', axis=1)
    y = data['Class']
    return X, y, scaler