import pandas as pd


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Crea nuevas variables sencillas y útiles para el análisis exploratorio."""
    df = df.copy()

    # Indica si el Pokémon tiene doble tipo.
    df["has_second_type"] = df["type_2"] != "Sin segundo tipo"

    # Indica si el Pokémon tiene habilidad oculta registrada.
    df["has_hidden_ability"] = df["hidden_ability"].notna()

    # Clasificación sencilla del poder total según base_stat_total.
    df["power_level"] = pd.cut(
        df["base_stat_total"],
        bins=[0, 330, 450, 580, 1200],
        labels=["bajo", "medio", "alto", "muy alto"],
        include_lowest=True,
    )

    return df
