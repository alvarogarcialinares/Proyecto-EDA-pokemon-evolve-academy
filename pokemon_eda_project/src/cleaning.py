import pandas as pd

GENERATION_MAP = {
    "gen-i": 1,
    "gen-ii": 2,
    "gen-iii": 3,
    "gen-iv": 4,
    "gen-v": 5,
    "gen-vi": 6,
    "gen-vii": 7,
    "gen-viii": 8,
    "gen-ix": 9,
}

# Columnas que se eliminan del dataset procesado para centrar el análisis.
# La idea es evitar columnas demasiado descriptivas, textuales o poco necesarias
# para este EDA inicial de estadísticas, tipos y generaciones.
COLUMNS_TO_DROP = [
    "is_mythical",
    "color",
    "shape",
    "egg_groups",
    "habitat",
    "growth_rate",
    "capture_rate",
    "base_happiness",
    "base_experience",
    "genus",
    "evolution_chain_id",
    "flavor_text",
    "sprite_url",
]


def _normal_abilities(row: pd.Series) -> pd.Series:
    """Separa habilidades normales eliminando la habilidad oculta si está repetida.

    En el dataset original, la columna abilities incluye varias habilidades separadas por '|'.
    En algunos casos, la habilidad oculta también aparece en hidden_ability.
    Para evitar duplicidades, dejamos hasta dos habilidades normales y mantenemos
    hidden_ability como columna independiente.
    """
    abilities_value = row.get("abilities")
    hidden_value = row.get("hidden_ability")

    if pd.isna(abilities_value):
        abilities = []
    else:
        abilities = [str(ability).strip() for ability in str(abilities_value).split("|") if str(ability).strip()]

    if pd.notna(hidden_value):
        hidden_value = str(hidden_value).strip()
        abilities = [ability for ability in abilities if ability != hidden_value]

    ability_1 = abilities[0] if len(abilities) > 0 else pd.NA
    ability_2 = abilities[1] if len(abilities) > 1 else pd.NA

    return pd.Series({"ability_1": ability_1, "ability_2": ability_2})


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Limpia el dataset de Pokémon para dejarlo preparado para el EDA."""
    df = df.copy()

    # Normalización básica de nombres por si el archivo original cambia ligeramente.
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Eliminamos duplicados exactos si existieran.
    df = df.drop_duplicates()

    # Conversión de generación textual a número para poder ordenar y agrupar mejor.
    df["generation"] = df["generation"].map(GENERATION_MAP).astype("Int64")

    # Nos aseguramos de que las columnas numéricas principales tengan tipo numérico.
    numeric_columns = [
        "hp", "attack", "defense", "sp_attack", "sp_defense", "speed",
        "base_stat_total", "height_m", "weight_kg",
    ]
    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    # Separamos habilidades normales y mantenemos la oculta como columna independiente.
    ability_columns = df.apply(_normal_abilities, axis=1)
    df = pd.concat([df, ability_columns], axis=1)

    # type_2 vacío no es un error: significa que el Pokémon tiene un único tipo.
    df["type_2"] = df["type_2"].fillna("Sin segundo tipo")

    # Eliminamos columnas que no se usarán en el análisis principal.
    columns_to_drop = [column for column in COLUMNS_TO_DROP if column in df.columns]
    df = df.drop(columns=columns_to_drop)

    return df
