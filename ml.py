# ml.py - train a Random Forest model from a CSV file
import json
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, mean_absolute_error, r2_score


def train_model(file, target, task):
    # 1. read the CSV
    df = pd.read_csv(file)

    # 2. basic checks
    if target not in df.columns:
        raise ValueError("Target column not found")
    # remove rows where the answer is empty
    df = df.dropna(subset=[target])
    if len(df) < 5:
        raise ValueError("Dataset must contain at least 5 rows")
    if len(df.columns) < 2:
        raise ValueError("Dataset needs at least one feature column")

    # 3. X = input columns, y = column to predict
    X = df.drop(columns=[target])
    y = df[target]

    # remove text columns that are almost unique (titles, links)
    for column in X.select_dtypes(exclude="number").columns:
        if X[column].nunique() > 0.5 * len(X):
            X = X.drop(columns=[column])
    if X.shape[1] == 0:
        raise ValueError("No usable feature columns found")
    features = X.columns.tolist()

    # 4. find text columns, fill their empty cells with the most common value
    text_columns = X.select_dtypes(exclude="number").columns.tolist()
    for column in text_columns:
        X[column] = X[column].fillna(X[column].mode()[0])

    # 5. change text columns into 0/1 number columns
    X = pd.get_dummies(X, columns=text_columns, dtype=int)

    # 6. split: 75% to learn, 25% to test
    #    stratify keeps the same mix of classes in both parts
    stratify = None
    if task == "classification" and y.value_counts().min() >= 2:
        stratify = y
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=stratify)

    # 7. fill empty number cells with the middle value (median)
    middle = X_train.median()
    X_train = X_train.fillna(middle)
    X_test = X_test.fillna(middle)

    # 8. choose the model
    if task == "classification":
        model = RandomForestClassifier(n_estimators=120, random_state=42)
    else:
        model = RandomForestRegressor(n_estimators=120, random_state=42)

    # 9. train and predict
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    # 10. check how good the model is
    if task == "classification":
        accuracy = accuracy_score(y_test, predictions)
        metrics = {"accuracy": round(float(accuracy), 4)}
    else:
        mae = mean_absolute_error(y_test, predictions)
        r2 = r2_score(y_test, predictions)
        metrics = {"mae": round(float(mae), 4), "r2": round(float(r2), 4)}

    # 11. first 8 rows, to show on screen
    preview = json.loads(df.head(8).to_json(orient="records"))

    # 12. test rows together with the model's guess
    result_table = df.loc[X_test.index[:20]].copy()
    result_table["predicted"] = predictions[:20]
    results = json.loads(result_table.to_json(orient="records"))

    return {"rows": len(df), "features": features, "target": target, "task": task,
            "metrics": metrics, "preview": preview, "results": results}