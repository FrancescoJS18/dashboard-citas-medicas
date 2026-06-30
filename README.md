# Dashboard de Gestión de Citas Médicas

Proyecto del Laboratorio 13 — Curso de Business Intelligence and Big Data (UCV, Ciclo VII).

## Descripción
Plataforma Inteligente de Gestión de Citas Médicas para el Hospital de Lima Norte. Permite analizar el comportamiento de las citas médicas, identificar especialidades con mayor demanda, detectar cancelaciones/ausencias y predecir la demanda futura mediante un dashboard interactivo construido con Streamlit.

## Contenido del repositorio
- `app.py`: código fuente del dashboard interactivo.
- `citas_medicas.csv`: dataset simulado de 5,000 registros de citas médicas.
- `requirements.txt`: dependencias del proyecto.
- `Laboratorio_13_BI_BigData.ipynb`: notebook de Google Colab con el análisis exploratorio y predictivo.

## Tecnologías utilizadas
- Google Colab
- Python (Pandas, NumPy, Scikit-Learn)
- Plotly
- Streamlit Community Cloud

## Cómo ejecutar localmente
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Despliegue
La aplicación fue desplegada en Streamlit Community Cloud conectando este repositorio de GitHub.

## Autor
Francesco Daniel Colonia Soto — Universidad César Vallejo, Ingeniería de Sistemas
