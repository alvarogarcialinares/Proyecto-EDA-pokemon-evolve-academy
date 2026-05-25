from src.config import RAW_PATH, OUT_PATH, FIGURES_PATH
from src.io import load_csv, save_csv
from src.cleaning import clean
from src.features import build_features
from src.utils import assert_columns
from src.viz import (
    plot_base_stat_distribution,
    plot_type_counts,
    plot_generation_counts,
    plot_legendary_boxplot,
    plot_size_power_bubble,
    plot_type_average_power,
    plot_power_level_counts,
    plot_second_type_boxplot,
    plot_generation_average_power,
    plot_legendary_counts_by_generation,
    plot_generation_average_power_by_legendary,
    plot_height_vs_base_stat_total,
    plot_weight_vs_base_stat_total,
)


def main():
    required_columns = [
        "pokedex_number", "name", "type_1", "type_2", "hp", "attack", "defense",
        "sp_attack", "sp_defense", "speed", "base_stat_total", "generation",
        "abilities", "hidden_ability", "is_legendary", "is_baby",
    ]

    df = load_csv(RAW_PATH)
    assert_columns(df, required_columns)

    df = clean(df)
    df = build_features(df)

    save_csv(df, OUT_PATH)


    plot_base_stat_distribution(df, FIGURES_PATH / "01_base_stat_distribution.png")
    plot_type_counts(df, FIGURES_PATH / "02_type_counts.png")
    plot_generation_counts(df, FIGURES_PATH / "03_generation_counts.png")
    plot_legendary_boxplot(df, FIGURES_PATH / "04_legendary_boxplot.png")
    plot_size_power_bubble(df, FIGURES_PATH / "05_size_power_bubble.png")
    plot_type_average_power(df, FIGURES_PATH / "06_type_average_power.png")
    plot_power_level_counts(df, FIGURES_PATH / "07_power_level_counts.png")
    plot_second_type_boxplot(df, FIGURES_PATH / "08_second_type_boxplot.png")
    plot_generation_average_power(df, FIGURES_PATH / "09_generation_average_power.png")
    plot_legendary_counts_by_generation(df, FIGURES_PATH / "10_legendary_counts_by_generation.png")
    plot_generation_average_power_by_legendary(df, FIGURES_PATH / "11_generation_power_by_legendary.png")
    plot_height_vs_base_stat_total(df, FIGURES_PATH / "12_height_vs_base_stat_total.png")
    plot_weight_vs_base_stat_total(df, FIGURES_PATH / "13_weight_vs_base_stat_total.png")

    print(f"Dataset procesado guardado en: {OUT_PATH}")
    print(f"Gráficos guardados en: {FIGURES_PATH}")


if __name__ == "__main__":
    main()
