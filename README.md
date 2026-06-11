# 👥 Employee Attrition Dashboard

Dashboard analítico de **rotación laboral** construido con Dash, Plotly y scikit-learn.  
Predice qué empleados tienen mayor riesgo de abandonar la empresa usando Regresión Logística.

---

## 🗂️ Estructura del Proyecto

```
employee_attrition/
├── app.py                      # Archivo principal (punto de entrada)
├── requirements.txt
├── assets/
│   └── custom.css              # Estilos globales pastel
├── data/
│   ├── generate_data.py        # Genera dataset sintético
│   └── employee_data.csv       # (generado automáticamente)
├── model/
│   ├── train_model.py          # Entrena y serializa el modelo
│   └── model.pkl               # (generado automáticamente)
└── tabs/
    ├── contextoproblema.py     # Pestaña 1: Impacto empresarial
    ├── metodologia.py          # Pestaña 2: Dataset + pipeline
    ├── eda.py                  # Pestaña 3: Análisis exploratorio
    ├── metricasmodelo.py       # Pestaña 4: Métricas del modelo
    └── prediccionmodelo.py     # Pestaña 5: Predicción interactiva
```

---

## ⚡ Instalación y Ejecución

### 1. Requisitos previos
- Python **3.10** o **3.11** (recomendado)
- pip actualizado

### 2. Crear entorno virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Generar datos y entrenar el modelo

```bash
# Desde la carpeta raíz del proyecto
python data/generate_data.py     # Crea data/employee_data.csv
python model/train_model.py      # Crea model/model.pkl
```

### 5. Lanzar el dashboard

```bash
python app.py
```

Abre tu navegador en: **http://localhost:8050**

---

## 📋 Pestañas del Dashboard

| Pestaña | Contenido |
|---|---|
| 🏢 Contexto | Impacto empresarial, KPIs, causas y consecuencias |
| ⚙️ Metodología | Descripción del dataset y pipeline ML |
| 🔎 EDA | Dona, barplot, histogramas, correlación |
| 📐 Métricas | Accuracy, F1, ROC, Matriz de Confusión |
| 🎯 Predicción | Formulario interactivo de predicción en tiempo real |

---

## 🛠️ Stack Tecnológico

- **Dash 2.x** — Framework web reactivo para Python
- **Dash Bootstrap Components** — Componentes UI con Bootstrap 5
- **Plotly** — Visualizaciones interactivas
- **scikit-learn** — Pipeline de ML: StandardScaler + LogisticRegression
- **pandas / NumPy** — Manipulación y generación de datos

---

## 📝 Notas

- El dataset es **sintético**: generado con NumPy con correlaciones realistas.  
- El modelo es una **regresión logística** con C=0.8, entrenada con 80% de los datos.  
- Para producción, reemplaza `generate_data.py` con tu fuente de datos real y `model.pkl` se re-entrena.
