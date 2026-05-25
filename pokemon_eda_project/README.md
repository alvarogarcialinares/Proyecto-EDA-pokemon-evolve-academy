# Análisis exploratorio de datos Pokémon

## 1. Objetivo

El objetivo de este proyecto es realizar un análisis exploratorio de datos (EDA) sobre un dataset de Pokémon, aplicando una estructura reproducible con código modular en `src/`, un notebook explicativo y un pipeline ejecutable desde `main.py`.

El análisis se centra en estudiar estadísticas base, tipos, generaciones, habilidades y diferencias entre Pokémon legendarios y no legendarios. Además, se incorpora un pequeño bloque específico para explorar si el tamaño físico del Pokémon (altura y peso) guarda relación con su poder general.

## 2. Dataset

- Archivo utilizado: `data/raw/pokemon_complete.csv`
- Dataset original seleccionado: `pokemon_complete.xlsx`
- Número inicial de filas: 1350
- Número inicial de columnas: 31

Variables principales utilizadas:

- Identificación: `pokedex_number`, `name`
- Tipos: `type_1`, `type_2`
- Estadísticas: `hp`, `attack`, `defense`, `sp_attack`, `sp_defense`, `speed`, `base_stat_total`
- Características físicas: `height_m`, `weight_kg`
- Habilidades: `abilities`, `ability_1`, `ability_2`, `hidden_ability`
- Categorías: `generation`, `is_legendary`, `is_baby`

## 3. Preguntas de análisis

1. ¿Cómo se distribuye el poder total (`base_stat_total`) de los Pokémon?
2. ¿Qué tipos principales son más frecuentes?
3. ¿Existen diferencias claras entre Pokémon legendarios y no legendarios?
4. ¿Cómo varían las estadísticas medias por tipo principal y generación?
5. ¿Existe alguna relación entre el tamaño físico del Pokémon (`height_m`, `weight_kg`) y su poder general (`base_stat_total`)?
6. ¿Qué variables sencillas pueden ayudar a interpretar mejor el dataset?
7. ¿Cómo se distribuyen los niveles de poder definidos en el análisis?
8. ¿Hay diferencias visibles entre Pokémon con un tipo y con doble tipo?

## 4. Limpieza y transformaciones

Las principales decisiones de limpieza han sido:

- Conversión de `generation` desde valores textuales (`gen-i`, `gen-ii`, etc.) a números del 1 al 9.
- Tratamiento de `type_2`: los valores vacíos no se consideran error, sino Pokémon sin segundo tipo. Se reemplazan por `Sin segundo tipo`.
- Separación de `abilities` en `ability_1` y `ability_2`, manteniendo `hidden_ability` como columna independiente.
- Conversión de columnas numéricas principales con `pd.to_numeric()` para evitar errores de tipo.
- Eliminación de columnas que no se usan en el análisis principal para reducir ruido y evitar distracciones: `is_mythical`, `color`, `shape`, `egg_groups`, `habitat`, `growth_rate`, `capture_rate`, `base_happiness`, `base_experience`, `genus`, `evolution_chain_id`, `flavor_text` y `sprite_url`.

La eliminación de estas columnas no significa que no puedan ser útiles en otros análisis, sino que en este proyecto se prioriza un EDA más claro centrado en estadísticas, tipos, generaciones, habilidades y condición de legendario.

## 5. Features creadas

Se han creado las siguientes variables nuevas:

- `has_second_type`: indica si el Pokémon tiene doble tipo.
- `has_hidden_ability`: indica si tiene habilidad oculta registrada.
- `power_level`: clasificación del poder total en bajo, medio, alto o muy alto según `base_stat_total`.

La variable `power_level` no es una clasificación oficial de Pokémon. Se ha creado como agrupación propia del análisis para facilitar la interpretación de los resultados.

## 6. Pipeline del proyecto

El flujo del proyecto es:

```text
raw dataset -> limpieza -> creación de features -> visualización -> exportación
```

Archivos principales:

- `main.py`: ejecuta el pipeline completo.
- `notebooks/eda.ipynb`: contiene la explicación del análisis.
- `src/io.py`: funciones de carga y guardado.
- `src/cleaning.py`: funciones de limpieza.
- `src/features.py`: creación de nuevas variables.
- `src/viz.py`: funciones de visualización.
- `src/utils.py`: utilidades y validaciones.

## 7. Interpretación de gráficos

El proyecto genera trece gráficos en `reports/figures/`.

1. **Distribución de `base_stat_total`**: la media del dataset es 452.1 y la mediana es 475.0. El mínimo es 175 y el máximo es 1125. Esto indica que la mayor parte de los Pokémon se concentra en niveles intermedios de estadísticas, mientras que los valores muy altos corresponden a casos especiales.

2. **Número de Pokémon por tipo principal**: los tipos principales más frecuentes son Water (160), Normal (139), Grass (122), Electric (100) y Bug (95). Esto confirma que el dataset no está equilibrado por tipo.

3. **Número de Pokémon por generación**: la generación con más registros es la 1 con 238 Pokémon, mientras que la de menor tamaño es la 6 con 103. Esta diferencia debe interpretarse con cautela porque el dataset puede incluir formas alternativas.

4. **Legendarios vs no legendarios**: los Pokémon no legendarios tienen una media de `base_stat_total` de 435.5 y una mediana de 460.0. En cambio, los legendarios tienen una media de 622.3 y una mediana de 600.0. La separación es clara.

5. **Altura, peso y poder total**: este gráfico de burbujas combina `height_m`, `weight_kg` y `base_stat_total`. La relación entre altura y peso es positiva y relativamente visible (0.67). Sin embargo, la relación del tamaño físico con el poder total es más moderada: la correlación entre altura y `base_stat_total` es 0.26, y entre peso y `base_stat_total` es 0.36. Esto sugiere que los Pokémon grandes tienden algo más a ser fuertes, pero el tamaño no determina por sí solo su nivel de poder.

6. **Media de estadísticas por tipo principal**: los tipos con mayor media de `base_stat_total` son Dragon (544.7), Steel (504.7) y Psychic (488.4). Por la parte baja aparecen Bug (392.8), Normal (413.9) y Grass (435.5).

7. **Número de Pokémon por `power_level`**: la categoría más frecuente es `alto` con 581 Pokémon. Le siguen `bajo` (319), `medio` (267) y `muy alto` (183).

8. **Un tipo vs doble tipo**: los Pokémon con un solo tipo tienen una media de `base_stat_total` de 414.1, mientras que los de doble tipo alcanzan 481.1. En este dataset, los Pokémon de doble tipo tienden a mostrar estadísticas superiores.

9. **Media de estadísticas por generación**: la generación con mayor media de `base_stat_total` es la 9 (479.6), y la menor corresponde a la 2 (424.1). No se aprecia un crecimiento totalmente lineal, aunque sí diferencias entre generaciones.

10. **Legendarios por generación**: la generación con más legendarios es la 9 con 24 casos. Este dato ayuda a contextualizar algunas diferencias entre generaciones.

11. **Media por generación y condición de legendario**: en todas las generaciones, la línea de legendarios se sitúa por encima de la de no legendarios. Esto refuerza la asociación entre condición de legendario y mayor `base_stat_total`.

12. **Relación entre altura y estadísticas totales**: el gráfico de dispersión permite ver una tendencia positiva, pero bastante dispersa. La correlación obtenida (0.26) sugiere una relación débil o moderada: ser más alto no garantiza tener mejores estadísticas.

13. **Relación entre peso y estadísticas totales**: la relación entre peso y `base_stat_total` es algo más visible que en el caso de la altura. La correlación de 0.36 indica una asociación moderada, aunque siguen existiendo numerosos casos atípicos y mucha variabilidad.

## 8. Hallazgos principales

1. El dataset procesado contiene 1350 registros y 23 columnas, después de eliminar variables menos relevantes para este análisis.
2. La media de `base_stat_total` es 452.1 y la mediana 475.0, con una distribución centrada en valores intermedios.
3. `Water` es el tipo principal más frecuente, seguido de `Normal` y `Grass`.
4. Los Pokémon legendarios presentan una media de estadísticas claramente superior a la de los no legendarios.
5. Los Pokémon con doble tipo también muestran, de media, mayor `base_stat_total` que los de un solo tipo.
6. La categoría más frecuente de `power_level` es `alto`.
7. La relación entre tamaño físico y poder existe, pero es solo moderada: el peso se relaciona algo más con `base_stat_total` que la altura.

## 9. Cómo ejecutar el proyecto

Desde la carpeta raíz del proyecto:

```bash
pip install -r requirements.txt
python main.py
```

Para abrir el notebook:

```bash
jupyter notebook notebooks/eda.ipynb
```

También se puede abrir directamente desde VS Code y ejecutar todas las celdas.

## 10. Comandos básicos de Git utilizados

```bash
git init
git status
git add .
git commit -m "Primer análisis EDA de Pokemon"
```

## 11. Estructura del proyecto

```text
pokemon_eda_project/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/
│   │   └── pokemon_complete.csv
│   └── processed/
├── notebooks/
│   └── eda.ipynb
├── reports/
│   └── figures/
└── src/
    ├── __init__.py
    ├── config.py
    ├── io.py
    ├── cleaning.py
    ├── features.py
    ├── viz.py
    └── utils.py
```
