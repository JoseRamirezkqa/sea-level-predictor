import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import linregress
from scipy import stats
import numpy as np

def draw_plot():
    df = pd.read_csv('epa-sea-level.csv')
    fig, ax, = plt.subplots(figsize=(15,8))
    sns.scatterplot(data=df, x = 'Year', y = 'CSIRO Adjusted Sea Level', ax=ax)
    #crear la regresión lineal
    regresion_all  = stats.linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_predict = np.arange(df['Year'].min(),2051) #creo mis datos en x (desde el minimo de mi dataset hasta 2050)
    y_predict = regresion_all.slope*x_predict + regresion_all.intercept
    ax.plot(x_predict, y_predict, "r", label="Fit: All data")
    #creo la regresion desde los 2000
    regresion_2000 = stats.linregress(df[df['Year'] >= 2000]['Year'], df[df['Year'] >= 2000]['CSIRO Adjusted Sea Level'])
    x_predict_2000 = np.arange(2000, 2051)
    y_predict_2000 = regresion_2000.slope*x_predict_2000 + regresion_2000.intercept
    ax.plot(x_predict_2000, y_predict_2000, 'g', label="Fit: 2000 onwards" )
    ax.set_title('Rise in Sea Level')
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.legend()
    plt.tight_layout()
    plt.show()
    plt.savefig('sea_level_plot.png')
    return plt.gca()
draw_plot()
