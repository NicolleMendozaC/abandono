"""
train_model.py
Entrena un modelo de regresión logística para predecir attrition y guarda
el pipeline completo (preprocesador + modelo) en model/model.pkl
"""

import sys
import pickle
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, roc_curve,
)

# Añadir raíz al path para importar generate_data
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from data.generate_data import save_dataset

# ─── Rutas ────────────────────────────────────────────────────────────────────
DATA_PATH  = Path("data/employees.csv")
MODEL_PATH = Path("model/model.pkl")


def load_or_generate_data() -> pd.DataFrame:
    """Carga el dataset; si no existe lo genera."""
    if not DATA_PATH.exists():
        print("Dataset no encontrado. Generando datos sintéticos…")
        return save_dataset(str(DATA_PATH))
    return pd.read_csv(DATA_PATH)


def build_pipeline() -> Pipeline:
    """Construye el pipeline de preprocesamiento + clasificador."""
    numeric_features     = ["edad", "salario", "años_empresa",
                             "satisfaccion", "horas_trabajadas", "promociones"]
    categorical_features = ["departamento"]

    preprocessor = ColumnTransformer(transformers=[
        ("num", StandardScaler(),          numeric_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
    ])

    pipeline = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("classifier",   LogisticRegression(
            max_iter=500, random_state=42, class_weight="balanced"
        )),
    ])
    return pipeline


def train_and_save(test_size: float = 0.20) -> dict:
    """
    Entrena el modelo y lo persiste en MODEL_PATH.

    Returns:
        dict con métricas de evaluación sobre el conjunto de prueba.
    """
    df = load_or_generate_data()

    FEATURES = ["edad", "salario", "años_empresa", "departamento",
                 "satisfaccion", "horas_trabajadas", "promociones"]
    TARGET   = "abandono"

    X = df[FEATURES]
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42, stratify=y
    )

    pipeline = build_pipeline()
    pipeline.fit(X_train, y_train)

    # ── Métricas ──────────────────────────────────────────────────────────
    y_pred     = pipeline.predict(X_test)
    y_proba    = pipeline.predict_proba(X_test)[:, 1]
    fpr, tpr, thresholds = roc_curve(y_test, y_proba)

    metrics = {
        "accuracy":         round(accuracy_score(y_test, y_pred),       4),
        "precision":        round(precision_score(y_test, y_pred),      4),
        "recall":           round(recall_score(y_test, y_pred),         4),
        "f1":               round(f1_score(y_test, y_pred),             4),
        "roc_auc":          round(roc_auc_score(y_test, y_proba),       4),
        "confusion_matrix": confusion_matrix(y_test, y_pred).tolist(),
        "roc_curve": {
            "fpr": fpr.tolist(),
            "tpr": tpr.tolist(),
        },
        "feature_names":    FEATURES,
        "n_train":          len(X_train),
        "n_test":           len(X_test),
    }

    # ── Persistencia ──────────────────────────────────────────────────────
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump({"pipeline": pipeline, "metrics": metrics}, f)

    print(f"✔  Modelo guardado en '{MODEL_PATH}'")
    print(f"   Accuracy : {metrics['accuracy']:.2%}")
    print(f"   Precision: {metrics['precision']:.2%}")
    print(f"   Recall   : {metrics['recall']:.2%}")
    print(f"   F1-Score : {metrics['f1']:.2%}")
    print(f"   ROC-AUC  : {metrics['roc_auc']:.2%}")

    return metrics


def load_model() -> dict:
    """Carga el pipeline y métricas desde model.pkl."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"No se encontró '{MODEL_PATH}'. Ejecuta primero 'python model/train_model.py'."
        )
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)


if __name__ == "__main__":
    train_and_save()
