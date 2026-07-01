def normalize(df):
    df = df.copy()
    for c in ["cpu","mem","io"]:
        df[c] = (df[c]-df[c].min())/(df[c].max()-df[c].min()+1e-8)
    return df
