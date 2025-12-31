import numpy as np
import pandas as pd

def trade_balance(x, m):
    """
    Calculation of the trade balance of the market.

    Interpretation:
        Trade Surplus: A country exports more than it imports. This results in a net inflow of foreign currency.
        Trade Deficit: A country imports more than it exports. This results in a net outflow of foreign currency.
        Balance: Exports and imports are equal, a rare but ideal outcome in terms of trade balance. 

    Args:
        x (Integer/Float): Total value exports
        m (Integer/Float): Total Value imports

    Returns:
        Integer/Float: returns the trade balance of the market.
    """
    return x - m 


def coverage_ratio(x, m):
    """
    Market Coverage Ratio Calculation

    Interpretation:
        > 100%: The country exports more than it imports (trade surplus).
        < 100%: The country imports more than it exports (trade deficit).
        = 100%: Exports and imports are in balance.

    Args:
        x (Integer/Float): Total value exports
        m (Integer/Float): Total Value imports

    Returns:
        Integer/Float:
            1- Returns the coverage ratio
            2. If the value of imports is 0, it returns 0
    """
    
    return np.where(m == 0, 0, (x / m) * 100)
    
def calculo_hhi(data):
    """
    Function that calculates the Herfindahl-Hirschman Index (HHI).

    Sum of the squares of the market shares (percentage shares) of all HSs operating in a particular market

    Interpretation:
        0 to <1000: Low market concentration (competitive).
        1000 to 1800: Moderately concentrated market.
        >1800: Highly concentrated market (less competition).
        10,000: Absolute monopoly (a single company with 100% of the market).

    Args:
        data(pandas.Series with positive values): Value of all market transactions per code

    Returns: 
        Float: Returns a decimal number representing the HHI
    """

    exports = data.tolist()
            
    total_exports = sum(exports)
   
    summation = []
    for ex in exports:
        rate_hs = (ex / total_exports) ** 2
        summation.append(rate_hs)
    
    hhi = 0
    for s in summation:
        hhi = hhi + s

    return hhi * 10000

def lorenz_curve(df):
    """Function to calculate the values for calculate the Lorenz Curve.

    Args:
        df (pd.DataFrame): Data frame with the calues to calculate.
    Returns:
        pd.DataFrame: returns a dataframe with the columns added
    """
    df = df.sort_values(by='Value', ascending=True).reset_index(drop=True)
    code = df['Code'].tolist()
    value = df['Value'].tolist()
    total = sum(value)
    count = len(code)

    porcentaje_acum = []
    for i in range(count):
        porcentaje = (i + 1)/count * 100
        porcentaje_acum.append(porcentaje)

    porcentaje_valor = []
    for i in range(count):
        valor_acum = sum(value[0:i + 1])
        porc_valor = round((valor_acum / total) * 100, 4)
        porcentaje_valor.append(porc_valor)
    
    df['porcentaje_acum'] = porcentaje_acum
    df['porcentaje_valor'] = porcentaje_valor

    return df
    
def curva_lorenz_df(df, value_col="Value"):
    """Function to calculate the values for calculate the Lorenz Curve.

    Args:
        df (pd.DataFrame): Data frame with the calues to calculate.
    Returns:
        pd.DataFrame: returns a dataframe with the columns added
    """
    values = np.sort(df[value_col].values)
    values = np.insert(values, 0, 0)

    cum_values = np.cumsum(values)
    cum_values = cum_values / cum_values[-1]

    population = np.linspace(0, 1, len(cum_values))

    return pd.DataFrame({
        "population_cumu": population,
        "value_cumu": cum_values
    })

def gini_from_values(df):
    """Function to calculate the Gini Index.
    
    Args:
        df (pd.DataFrame): Data frame with the calues to calculate.
    Returns:
        Float: returns the Gini Index
    """

    values = np.array(df['Value'])
    values = np.sort(values)

    values = np.insert(values, 0, 0)   # (0,0)
    total = values.sum()

    y = np.cumsum(values) / total
    x = np.linspace(0, 1, len(y))

    area = np.trapezoid(y, x)
    gini = 1 - 2 * area
    return gini

def cagr(df, col2024 = 'Value_2024', col2014 = 'Value_2014', years = 11):
    """Function to calculate the Compound Annual Growth Rate (CAGR).

    Args:
        df (pd.DataFrame): Data frame with the calues to calculate.
        col2024 (str, optional): Column name for the final year. Defaults to 'value2024'.
        col2014 (str, optional): Column name for the initial year. Defaults to 'value2014'.
        years (int, optional): Number of years between the two columns. Defaults to 11.

    Returns:
        pd.DataFrame: returns a dataframe with the column added
    """
    df['CAGR'] = ((df[col2024] / df[col2014]) ** (1 / years) - 1) * 100
    return df