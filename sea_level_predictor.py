import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():

    # Importar datos
    df = pd.read_csv('epa-sea-level.csv')

    # Scatter plot
    fig, ax = plt.subplots(figsize=(12, 6))

    ax.scatter(
        df['Year'],
        df['CSIRO Adjusted Sea Level']
    )

    # Primera línea de regresión
    res = linregress(
        df['Year'],
        df['CSIRO Adjusted Sea Level']
    )

    years_extended = np.arange(1880, 2051)

    ax.plot(
        years_extended,
        res.intercept + res.slope * years_extended,
        'r'
    )

    # Segunda línea desde 2000
    df_recent = df[df['Year'] >= 2000]

    res_recent = linregress(
        df_recent['Year'],
        df_recent['CSIRO Adjusted Sea Level']
    )

    years_recent = np.arange(2000, 2051)

    ax.plot(
        years_recent,
        res_recent.intercept + res_recent.slope * years_recent,
        'green'
    )

    # Etiquetas
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')

    # Guardar
    fig.savefig('sea_level_plot.png')

    return fig