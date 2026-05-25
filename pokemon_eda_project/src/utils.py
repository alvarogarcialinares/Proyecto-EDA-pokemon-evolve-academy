import pandas as pd


def assert_columns(df: pd.DataFrame, required: list[str]) -> None:
    """Comprueba que el DataFrame contiene las columnas necesarias."""
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Faltan columnas obligatorias: {missing}")


def describe_dataframe(df: pd.DataFrame) -> dict:
    """Devuelve un resumen básico útil para el README o el notebook."""
    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "duplicated_rows": int(df.duplicated().sum()),
        "total_missing_values": int(df.isna().sum().sum()),
    }
