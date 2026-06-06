def profile_data(df):
    profile = {
        "columns": list(df.columns),
        "row_count": len(df),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "null_counts": df.isnull().sum().to_dict(),
        "sample_data": df.head(5).to_dict(orient="records")
    }
    return profile