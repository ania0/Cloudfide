import re

import pandas as pd

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:

    #Obsluga wyjatkow i blednych inputow

    if not re.match(r'^[a-z_A-Z\s\+\-\*]+$', role):
        return pd.DataFrame([])

    if not re.match(r'^[a-z_A-Z]+$', new_column):
        return pd.DataFrame([])

    for col in df.columns:
        if not re.match(r'^[a-z_A-Z]+$', col):
            return pd.DataFrame([])
    try:
        new_df = df.copy()
        new_df[new_column]=df.eval(role)
        return new_df
    except Exception as e:
        return pd.DataFrame([])




