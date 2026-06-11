"""
tabs/metodologia.py
Pestaña 2 – Metodología: descripción del dataset y del modelo utilizado.
"""

import dash_bootstrap_components as dbc
from dash import html, dash_table
import pandas as pd


# ─── Paleta pastel ────────────────────────────────────────────────────────────
CORAL    = "#FF9AA2"
YELLOW   = "#FFDAC1"
GREEN    = "#E2F0CB"
BLUE     = "#B5EAD7"
LAVENDER = "#C7CEEA"
PURPLE   = "#D4A5D5"


# ─── Descripción de variables ─────────────────────────────────────────────────
VARIABLES = pd.DataFrame([
    {"Variable": "edad",            "Tipo": "Numérica",    "Rango": "22 – 60",  "Descripción": "Edad del empleado en años"},
    {"Variable": "salario",         "Tipo": "Numérica",    "Rango": "1.200 – 12.000 USD", "Descripción": "Salario mensual en dólares"},
    {"Variable": "años_empresa",    "Tipo": "Numérica",    "Rango": "0 – 35",   "Descripción": "Antigüedad en la organización"},
    {"Variable": "departamento",    "Tipo": "Categórica",  "Rango": "6 categorías", "Descripción": "Área funcional del empleado"},
    {"Variable": "satisfaccion",    "Tipo": "Ordinal",     "Rango": "1 – 5",    "Descripción": "Nivel de satisfacción laboral reportado"},
    {"Variable": "horas_trabajadas","Tipo": "Numérica",    "Rango": "30 – 75",  "Descripción": "Promedio de horas trabajadas por semana"},
    {"Variable": "promociones",     "Tipo": "Numérica",    "Rango": "0 – 3",    "Descripción": "Número de ascensos recibidos"},
    {"Variable": "abandono",        "Tipo": "Binaria 🎯",  "Rango": "0 / 1",    "Descripción": "Variable objetivo: 1 = abandonó, 0 = se quedó"},
])


def _step_card(number: str, title: str, body: str, color: str) -> dbc.Col:
    return dbc.Col(
        dbc.Card([
            dbc.CardBody([
                html.Div([
                    html.Span(number, style={
                        "backgroundColor": color, "color": "#fff",
                        "borderRadius": "50%", "width": "36px", "height": "36px",
                        "display": "inline-flex", "alignItems": "center",
                        "justifyContent": "center", "fontWeight": "800",
                        "fontSize": "0.95rem", "marginRight": "10px",
                        "flexShrink": "0"
                    }),
                    html.Span(title, style={
                        "fontWeight": "700", "fontSize": "0.95rem",
                        "color": "#3d3d3d"
                    }),
                ], style={"display": "flex", "alignItems": "center",
                          "marginBottom": "0.6rem"}),
                html.P(body, style={
                    "fontSize": "0.84rem", "color": "#666",
                    "lineHeight": "1.6", "margin": "0"
                }),
            ])
        ], style={
            "border": f"1.5px solid {color}",
            "borderRadius": "14px",
            "boxShadow": "0 2px 8px rgba(0,0,0,0.06)",
        }),
        xs=12, md=6, lg=4,
        style={"marginBottom": "1rem"}
    )


def layout() -> html.Div:
    return html.Div([

        # ── Encabezado ────────────────────────────────────────────────────
        dbc.Row(
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H2("⚙️ Metodología",
                                style={"fontWeight": "800", "color": "#3d3d3d",
                                       "marginBottom": "0.4rem"}),
                        html.P(
                            "Descripción técnica del dataset sintético generado y del modelo "
                            "de Machine Learning empleado para predecir la rotación laboral.",
                            style={"color": "#666", "fontSize": "1rem",
                                   "margin": "0"}
                        ),
                    ], style={"padding": "1.8rem"}),
                    style={
                        "background": f"linear-gradient(135deg, {LAVENDER} 0%, {BLUE} 100%)",
                        "border": "none", "borderRadius": "20px",
                        "marginBottom": "2rem",
                        "boxShadow": "0 4px 16px rgba(0,0,0,0.07)"
                    }
                ),
                width=12
            )
        ),

        # ── Sección: Dataset ──────────────────────────────────────────────
        html.H5("📋 Dataset Sintético",
                style={"fontWeight": "700", "color": "#3d3d3d",
                       "marginBottom": "0.5rem"}),
        html.P(
            "El dataset fue generado con distribuciones estadísticas realistas que reproducen "
            "la correlación típica entre variables de RRHH y la probabilidad de abandono. "
            "Contiene 1.500 registros de empleados con 8 variables.",
            style={"color": "#666", "fontSize": "0.9rem",
                   "marginBottom": "1.2rem"}
        ),

        dbc.Row([
            dbc.Col(
                dbc.Card(
                    dbc.CardBody(
                        dash_table.DataTable(
                            data=VARIABLES.to_dict("records"),
                            columns=[{"name": c, "id": c} for c in VARIABLES.columns],
                            style_table={"overflowX": "auto"},
                            style_header={
                                "backgroundColor": LAVENDER,
                                "fontWeight": "700",
                                "border": "none",
                                "fontSize": "0.82rem",
                                "color": "#3d3d3d",
                            },
                            style_data={
                                "border": "none",
                                "fontSize": "0.83rem",
                                "color": "#444",
                            },
                            style_data_conditional=[
                                {"if": {"row_index": "odd"},
                                 "backgroundColor": "#f8f8ff"},
                                {"if": {"filter_query": '{Variable} = "abandono"'},
                                 "backgroundColor": "#fff0f1",
                                 "fontWeight": "700"},
                            ],
                            style_cell={
                                "padding": "10px 14px",
                                "fontFamily": "inherit",
                                "textAlign": "left",
                            },
                            page_action="none",
                        )
                    ),
                    style={
                        "border": "none", "borderRadius": "16px",
                        "boxShadow": "0 2px 12px rgba(0,0,0,0.07)",
                        "marginBottom": "2rem"
                    }
                ),
                width=12
            )
        ]),

        # ── Sección: Modelo ───────────────────────────────────────────────
        html.H5("🤖 Modelo: Regresión Logística",
                style={"fontWeight": "700", "color": "#3d3d3d",
                       "marginBottom": "0.5rem"}),
        html.P(
            "Se eligió la Regresión Logística por su interpretabilidad, velocidad de entrenamiento "
            "y buen desempeño en datasets de tamaño mediano con variables mixtas. Es el punto de "
            "partida estándar para problemas de clasificación binaria en RRHH.",
            style={"color": "#666", "fontSize": "0.9rem",
                   "marginBottom": "1.2rem"}
        ),

        dbc.Row([
            _step_card("1", "Preprocesamiento",
                       "Las variables numéricas se estandarizan con StandardScaler (media=0, σ=1). "
                       "La variable categórica 'departamento' se codifica con OneHotEncoder, "
                       "ignorando categorías desconocidas en inferencia.",
                       "#FF9AA2"),
            _step_card("2", "Pipeline Scikit-learn",
                       "Se utiliza un ColumnTransformer que aplica transformaciones independientes "
                       "según el tipo de variable, seguido del clasificador. Todo encapsulado "
                       "en un Pipeline reutilizable.",
                       "#FFDAC1"),
            _step_card("3", "Entrenamiento",
                       "División 80/20 con estratificación. Se usa class_weight='balanced' "
                       "para compensar el desbalance de clases típico en attrition datasets "
                       "(~25–30% positivos).",
                       "#B5EAD7"),
            _step_card("4", "Evaluación",
                       "Se reportan Accuracy, Precision, Recall, F1-Score y AUC-ROC. "
                       "Se genera la curva ROC y la matriz de confusión para análisis "
                       "visual del desempeño.",
                       "#C7CEEA"),
            _step_card("5", "Persistencia",
                       "El pipeline entrenado y las métricas de evaluación se guardan juntos "
                       "en model/model.pkl usando pickle. Así la app carga todo en un solo "
                       "objeto sin necesidad de re-entrenar.",
                       "#D4A5D5"),
            _step_card("6", "Inferencia en Tiempo Real",
                       "El dashboard carga el pkl al arrancar y expone un formulario donde "
                       "el usuario ingresa los datos de un empleado y obtiene la probabilidad "
                       "de abandono en milisegundos.",
                       "#E2F0CB"),
        ], className="g-3", style={"marginBottom": "2rem"}),

        # ── Limitaciones ──────────────────────────────────────────────────
        dbc.Row(
            dbc.Col(
                dbc.Alert([
                    html.H6("⚠️  Consideraciones Importantes",
                            style={"fontWeight": "700", "marginBottom": "0.5rem"}),
                    html.Ul([
                        html.Li("Los datos son sintéticos y no representan ninguna empresa real."),
                        html.Li("En producción se recomienda validar el modelo con datos históricos reales "
                                "y actualizar el entrenamiento periódicamente."),
                        html.Li("La Regresión Logística es un baseline interpretable; Gradient Boosting o "
                                "Random Forest pueden mejorar el AUC en datasets complejos."),
                        html.Li("Las predicciones son probabilísticas y deben usarse como insumo de decisión, "
                                "no como veredicto definitivo."),
                    ], style={"fontSize": "0.85rem", "marginBottom": "0",
                              "paddingLeft": "1.2rem"}),
                ], color="warning",
                   style={
                       "borderRadius": "14px",
                       "backgroundColor": "#fff9e6",
                       "border": "1.5px solid #FFDAC1",
                       "color": "#5a4a00"
                   }),
                width=12
            )
        ),

    ], style={"padding": "1.5rem"})
