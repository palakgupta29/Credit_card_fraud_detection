import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score
from preprocess import load_data, preprocess_data

DATA_PATH = "data/creditcard.csv"


def train():
    data = load_data(DATA_PATH)
    X, y, scaler = preprocess_data(data)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    model = RandomForestClassifier(n_estimators=100)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    probs = model.predict_proba(X_test)[:, 1]

    print(classification_report(y_test, preds))
    print("ROC AUC:", roc_auc_score(y_test, probs))

    joblib.dump(model, "model.pkl")
    joblib.dump(scaler, "scaler.pkl")


if __name__ == "__main__":
    train()