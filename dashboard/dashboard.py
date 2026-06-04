import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="UrbanWatch",
    layout="wide"
)

st.title("UrbanWatch — Dashboard Inteligente")

st.markdown(
    "Monitoramento urbano em tempo real com FastAPI + Streamlit"
)

try:

    response = requests.get(
        "http://127.0.0.1:8000/urban-data"
    )

    result = response.json()

    data = result["data"]

    st.success("Sistema online")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Temperatura",
        f'{data["temperature"]}°C'
    )

    col2.metric(
        "Umidade",
        f'{data["humidity"]}%'
    )

    col3.metric(
        "Integridade",
        f'{data["integrity_score"]}%'
    )

    chart_data = pd.DataFrame({
        "Métrica": [
            "Temperatura",
            "Umidade",
            "Integridade"
        ],
        "Valor": [
            data["temperature"],
            data["humidity"],
            data["integrity_score"]
        ]
    })

    fig = px.bar(
        chart_data,
        x="Métrica",
        y="Valor",
        title="Métricas Urbanas",
        text="Valor"
    )

    fig.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(f'Fonte dos dados: {result["source"]}')

except Exception as e:

    st.error("Backend offline")

    st.code(str(e))