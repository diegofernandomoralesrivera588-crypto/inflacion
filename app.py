import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px

df = pd.read_csv('limpio.csv')
st.title('APP 1')

fig = px.line(df, x='ANIO', y='INFLACION', title='Cómo cambia la inflación a lo largo de los años')
fig.update_traces(line_color='red')
fig.update_traces(line_color='red', hovertemplate='Año: %{x}<br>Inflación: %{y}%')
fig.update_layout(
    xaxis_title='Años',
    yaxis_title='Inflación (%)',
    xaxis=dict(
        rangeselector=dict(
            buttons=list([
                dict(count=5, label="Últimos 5 años", step="year", stepmode="backward"),
                dict(count=10, label="Últimos 10 años", step="year", stepmode="backward"),
                dict(step="all")
            ])
        ),
        rangeslider=dict(visible=True),
        type="linear"
    )
)
fig.update_layout(xaxis_title='Años', yaxis_title='Inflación')
st.plotly_chart(fig)
fig_2 = px.line(df, x='ANIO', y='PIB', title='Cómo cambia el PIB a lo largo de los años')
fig_2.update_traces(line_color='red')
fig_2.update_traces(line_color='blue', hovertemplate='Año: %{x}<br>PIB: %{y} millones')
fig_2.update_layout(xaxis_title='Años', yaxis_title='Pib')
fig_2.update_layout(
    xaxis_title='Años',
    yaxis_title='PIB',
    xaxis=dict(
        rangeselector=dict(
            buttons=list([
                dict(count=5, label="Últimos 5 años", step="year", stepmode="backward"),
                dict(count=10, label="Últimos 10 años", step="year", stepmode="backward"),
                dict(step="all")
            ])
        ),
        rangeslider=dict(visible=True),
        type="linear"
    )
)
st.plotly_chart(fig_2)

fig_3 = px.line(df, x='ANIO', y='DESEMPLEO', title='Cómo cambia el desempleo a lo largo de los años')
fig_3.update_traces(line_color='red')
fig_3.update_traces(line_color='green', hovertemplate='Año: %{x}<br>Desempleo: %{y}%')
fig_3.update_layout(xaxis_title='Años', yaxis_title='Desempleo')
fig_3.update_layout(
    xaxis_title='Años',
    yaxis_title='Desempleo',
    xaxis=dict(
        rangeselector=dict(
            buttons=list([
                dict(count=5, label="Últimos 5 años", step="year", stepmode="backward"),
                dict(count=10, label="Últimos 10 años", step="year", stepmode="backward"),
                dict(step="all")
            ])
        ),
        rangeslider=dict(visible=True),
        type="linear"
    )
)
st.plotly_chart(fig_3)

fig.update_layout(xaxis_title='Años', yaxis_title='Inflación')
fig_2.update_layout(xaxis_title='Años', yaxis_title='Pib')
fig_3.update_layout(xaxis_title='Años', yaxis_title='Desempleo')
