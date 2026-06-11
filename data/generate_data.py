"""
generate_data.py
Genera un dataset sintético realista de rotación laboral (employee attrition).
Las correlaciones están amplificadas para que el modelo logístico tenga
un rendimiento más representativo (~AUC 0.75+).
"""

import numpy as np
import pandas as pd
from pathlib import Path

# ─── Reproducibilidad ────────────────────────────────────────────────────────
SEED = 42
np.random.seed(SEED)

# ─── Parámetros ───────────────────────────────────────────────────────────────
N = 1500
DEPARTAMENTOS = ["Ventas", "TI", "RRHH", "Finanzas", "Operaciones", "Marketing"]
DEPT_WEIGHTS  = [0.25, 0.20, 0.10, 0.15, 0.20, 0.10]


def generate_dataset(n: int = N) -> pd.DataFrame:
    """
    Genera un DataFrame con señal fuerte para que la Regresión Logística
    obtenga métricas realistas (AUC ~0.75–0.82).
    """
    edad            = np.random.randint(22, 61, n)
    años_empresa    = np.clip(np.random.poisson(lam=5, size=n), 0, 35)
    departamento    = np.random.choice(DEPARTAMENTOS, size=n, p=DEPT_WEIGHTS)
    satisfaccion    = np.random.choice([1, 2, 3, 4, 5], size=n,
                                       p=[0.12, 0.20, 0.28, 0.25, 0.15])
    horas_trabajadas = np.clip(np.random.normal(45, 9, n), 30, 75).astype(int)
    promociones     = np.random.choice([0, 1, 2, 3], size=n,
                                        p=[0.50, 0.30, 0.15, 0.05])

    salario_base = 1500 + edad * 30 + años_empresa * 80
    dept_bonus = {
        "TI": 800, "Finanzas": 600, "Marketing": 200,
        "Ventas": 300, "RRHH": 0, "Operaciones": 100
    }
    salario = salario_base + np.array([dept_bonus[d] for d in departamento])
    salario = (salario + np.random.normal(0, 200, n)).clip(1200, 12000).astype(int)

    # ── Logit con señal fuerte ─────────────────────────────────────────────
    # satisfacción y salario dominan; horas y promociones aportan
    logit = (
        2.0                                      # intercepto
        - 0.80 * satisfaccion                    # 1-5  → fuerte negativo
        - 0.00020 * salario                      # precio por USD
        - 0.12 * años_empresa                    # retención por antigüedad
        - 0.40 * promociones                     # retención por ascensos
        + 0.06 * (horas_trabajadas - 45)         # burnout
        - 0.02 * (edad - 35)                     # ligero efecto edad
        + 0.30 * np.isin(departamento,
                         ["Ventas", "TI"]).astype(float)  # depto de riesgo
        + 0.35 * np.random.randn(n)              # ruido moderado
    )
    prob_abandono = 1 / (1 + np.exp(-logit))
    abandono = (np.random.rand(n) < prob_abandono).astype(int)

    return pd.DataFrame({
        "edad":             edad,
        "salario":          salario,
        "años_empresa":     años_empresa,
        "departamento":     departamento,
        "satisfaccion":     satisfaccion,
        "horas_trabajadas": horas_trabajadas,
        "promociones":      promociones,
        "abandono":         abandono,
    })


def save_dataset(path: str = "data/employees.csv") -> pd.DataFrame:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    df = generate_dataset()
    df.to_csv(output, index=False)
    print(f"✔  Dataset guardado en '{output}' — {len(df)} registros, "
          f"tasa abandono: {df['abandono'].mean():.1%}")
    return df


if __name__ == "__main__":
    save_dataset()
