import pandas as pd

def value_to_eur(df, col, rate=0.95):
    """
    Convierte una columna monetaria de USD a EUR..

    The function modifies the original dataframe

    Args:
        df (pd.DataFrame): DataFrame that contains the column to convert.
        col (str): Name of the column with the values to convert.
        rate (float, optional): USD → EUR exchange rate. Default 0.95.

    Returns:
        pd.DataFrame: DataFrame con la columna convertida a millones de EUR.
    """

    if col not in df.columns:
        raise ValueError(f"The column '{col}' does not exist in the DataFrame")

    if (df[col] < 0).any():
        raise ValueError("The column contains negative values")

    df[col] = df[col] * rate

    pd.set_option('display.float_format', '{:.2f}'.format)

    return df

def value_to_M(df, col):
    """
    Convert a column of currency to millions.

    The function modifies the original dataframe

    Args:
        df (pd.DataFrame): DataFrame that contains the column to convert.
        col (str): Name of the column with the values to convert.

    Returns:
        pd.DataFrame: DataFrame with the column modificated to millons.
    """

    if col not in df.columns:
        raise ValueError(f"The column '{col}' does not exist in the DataFrame")

    if (df[col] < 0).any():
        raise ValueError("The column contains negative values")

    df.loc[:, col] = (df.loc[:, col] / 1_000_000)


    return df