from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def _save_or_show(fig, save_path: str | Path | None = None) -> None:
    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(save_path, bbox_inches="tight", dpi=150)
        plt.close(fig)
    else:
        plt.show()


def plot_base_stat_distribution(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["base_stat_total"].dropna(), bins=30)
    ax.set_title("Distribución del total de estadísticas base")
    ax.set_xlabel("Base stat total")
    ax.set_ylabel("Número de Pokémon")
    _save_or_show(fig, save_path)


def plot_type_counts(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    type_counts = df["type_1"].value_counts().sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(8, 6))
    type_counts.plot(kind="barh", ax=ax)
    ax.set_title("Número de Pokémon por tipo principal")
    ax.set_xlabel("Número de Pokémon")
    ax.set_ylabel("Tipo principal")
    _save_or_show(fig, save_path)


def plot_generation_counts(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    generation_counts = df["generation"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(8, 5))
    generation_counts.plot(kind="bar", ax=ax)
    ax.set_title("Número de Pokémon por generación")
    ax.set_xlabel("Generación")
    ax.set_ylabel("Número de Pokémon")
    ax.tick_params(axis="x", rotation=0)
    _save_or_show(fig, save_path)


def plot_legendary_boxplot(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    data = [
        df.loc[df["is_legendary"] == False, "base_stat_total"].dropna(),
        df.loc[df["is_legendary"] == True, "base_stat_total"].dropna(),
    ]
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.boxplot(data, tick_labels=["No legendario", "Legendario"])
    ax.set_title("Total de estadísticas: legendarios vs no legendarios")
    ax.set_xlabel("Categoría")
    ax.set_ylabel("Base stat total")
    _save_or_show(fig, save_path)


def plot_size_power_bubble(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    plot_df = df[["height_m", "weight_kg", "base_stat_total"]].dropna().copy()
    size_values = plot_df["base_stat_total"]
    bubble_size = size_values * 0.8

    fig, ax = plt.subplots(figsize=(9, 6))
    scatter = ax.scatter(
        plot_df["height_m"],
        plot_df["weight_kg"],
        s=bubble_size,
        c=plot_df["base_stat_total"],
        alpha=0.35,
    )
    ax.set_title("Altura, peso y poder total de los Pokémon")
    ax.set_xlabel("Altura (m)")
    ax.set_ylabel("Peso (kg)")
    fig.colorbar(scatter, ax=ax, label="Base stat total")
    _save_or_show(fig, save_path)


def plot_type_average_power(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    type_power = df.groupby("type_1")["base_stat_total"].mean().sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(8, 6))
    type_power.plot(kind="barh", ax=ax)
    ax.set_title("Media de estadísticas base por tipo principal")
    ax.set_xlabel("Media de base stat total")
    ax.set_ylabel("Tipo principal")
    _save_or_show(fig, save_path)


def plot_power_level_counts(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    power_counts = df["power_level"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(7, 5))
    power_counts.plot(kind="bar", ax=ax)
    ax.set_title("Número de Pokémon por nivel de poder")
    ax.set_xlabel("Nivel de poder")
    ax.set_ylabel("Número de Pokémon")
    ax.tick_params(axis="x", rotation=0)
    _save_or_show(fig, save_path)


def plot_second_type_boxplot(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    data = [
        df.loc[df["has_second_type"] == False, "base_stat_total"].dropna(),
        df.loc[df["has_second_type"] == True, "base_stat_total"].dropna(),
    ]
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.boxplot(data, tick_labels=["Un tipo", "Doble tipo"])
    ax.set_title("Total de estadísticas según número de tipos")
    ax.set_xlabel("Categoría")
    ax.set_ylabel("Base stat total")
    _save_or_show(fig, save_path)


def plot_generation_average_power(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    generation_power = df.groupby("generation")["base_stat_total"].mean().sort_index()
    fig, ax = plt.subplots(figsize=(8, 5))
    generation_power.plot(kind="line", marker="o", ax=ax)
    ax.set_title("Media de estadísticas base por generación")
    ax.set_xlabel("Generación")
    ax.set_ylabel("Media de base stat total")
    ax.tick_params(axis="x", rotation=0)
    _save_or_show(fig, save_path)


def plot_legendary_counts_by_generation(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    legendary_counts = pd.crosstab(df["generation"], df["is_legendary"])
    legendary_counts = legendary_counts.rename(columns={False: "No legendario", True: "Legendario"})
    fig, ax = plt.subplots(figsize=(8, 5))
    legendary_counts.plot(kind="bar", stacked=True, ax=ax)
    ax.set_title("Pokémon legendarios y no legendarios por generación")
    ax.set_xlabel("Generación")
    ax.set_ylabel("Número de Pokémon")
    ax.tick_params(axis="x", rotation=0)
    ax.legend(title="Categoría")
    _save_or_show(fig, save_path)


def plot_generation_average_power_by_legendary(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    generation_power = (
        df.groupby(["generation", "is_legendary"])["base_stat_total"]
        .mean()
        .unstack()
        .rename(columns={False: "No legendario", True: "Legendario"})
    )
    fig, ax = plt.subplots(figsize=(8, 5))
    generation_power.plot(kind="line", marker="o", ax=ax)
    ax.set_title("Media de estadísticas por generación y categoría")
    ax.set_xlabel("Generación")
    ax.set_ylabel("Media de base stat total")
    ax.tick_params(axis="x", rotation=0)
    ax.legend(title="Categoría")
    _save_or_show(fig, save_path)


def plot_height_vs_base_stat_total(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    plot_df = df[["height_m", "base_stat_total"]].dropna().copy()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(plot_df["height_m"], plot_df["base_stat_total"], alpha=0.4)
    ax.set_title("Relación entre altura y estadísticas totales")
    ax.set_xlabel("Altura (m)")
    ax.set_ylabel("Base stat total")
    _save_or_show(fig, save_path)


def plot_weight_vs_base_stat_total(df: pd.DataFrame, save_path: str | Path | None = None) -> None:
    plot_df = df[["weight_kg", "base_stat_total"]].dropna().copy()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(plot_df["weight_kg"], plot_df["base_stat_total"], alpha=0.4)
    ax.set_title("Relación entre peso y estadísticas totales")
    ax.set_xlabel("Peso (kg)")
    ax.set_ylabel("Base stat total")
    _save_or_show(fig, save_path)


def plot_graph(df: pd.DataFrame) -> None:
    """Función genérica para mantener compatibilidad con la plantilla inicial."""
    plot_base_stat_distribution(df)
