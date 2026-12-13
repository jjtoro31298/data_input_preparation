# AHT Agrology – Municipal Input Preparation
**Automatic preparation of the spatial inputs of a municipality from national data (ArcGIS Pro / Python)**
**Preparación automática de los insumos espaciales de un municipio a partir de información nacional (ArcGIS Pro / Python)**

---

## 🇬🇧 English

### Overview
The Homogeneous Land Areas (AHT) process is carried out municipality by municipality, but the base data (climate, precipitation, map-sheet grid, DEM, municipal boundaries) are national datasets. Before starting, each municipality's inputs have to be cut out of those national layers, which is repetitive and easy to do inconsistently.

This ArcGIS Pro script tool does it in one run: given a municipality code, it creates a new geodatabase with all the clipped layers and the terrain rasters (DEM, slope and hillshade) ready to use.

### How it works
1. A new file geodatabase named after the municipality is created, with a feature dataset called `AHT`. Its coordinate system is taken from the national climate layer.
2. The municipal boundary is selected from the national municipalities layer using the municipality code (`MpCodigo`).
3. The national map-sheet grid (for the chosen cartography scale), precipitation and climate layers are clipped with that boundary.
4. The national DEM is clipped to the municipality and projected to the coordinate system of the dataset.
5. Slope (percent rise) and hillshade are generated from the DEM with Spatial Analyst.
6. Progress messages are shown while each layer is generated.

### Parameters
| # | Parameter | Description |
|---|-----------|-------------|
| 0 | Inputs geodatabase | GDB with the national feature classes (boundaries, precipitation, climate, map-sheet grids) |
| 1 | Municipality code | Unique code of the municipality in the national boundaries layer |
| 2 | Municipality name | Without accents or special characters; used to name the outputs |
| 3 | Cartography scale | Scale of the national map-sheet grid to use |
| 4 | National DEM | National 12 m DEM raster |
| 5 | Output folder | Where the municipality's geodatabase is created |

### Output
A geodatabase `<MUNICIPALITY>.gdb` containing:
- Feature dataset `AHT`: `Limite_<name>`, `Grilla_<name>`, `Precipitacion_<name>`, `Clima_<name>`.
- Rasters: `dem_<name>`, `slope_<name>`, `sombras_<name>` (hillshade).

### Repository structure
```
├── src/
│   └── 0_Prepara_insumos.py   # ArcGIS Pro script tool
├── requirements.txt
├── .gitignore
└── README.md
```

### Requirements and usage
- ArcGIS Pro (provides `arcpy`, `pandas` and `numpy`) with the **Spatial Analyst** extension.
- A national inputs geodatabase organized as the script expects (feature datasets and layer names are defined at the top of the script).
- Add `src/0_Prepara_insumos.py` as a script tool in a toolbox with the six parameters above and run it from ArcGIS Pro.
- The output geodatabase must not already exist in the output folder.

### Data availability
The national datasets and the generated geodatabases are **not included**: they are restricted-use and/or very large. The expected inputs are described above.

### Notes
- Developed for the Agrology Subdirectorate workflow.
- Author: **Juan José Toro Yepes** · juantoro31296@gmail.com

---

## 🇪🇸 Español

### Descripción general
El proceso de Áreas Homogéneas de Tierras (AHT) se hace municipio por municipio, pero los datos base (clima, precipitación, grilla de planchas, DEM y límites municipales) son nacionales. Antes de empezar hay que recortar los insumos de cada municipio de esas capas nacionales, una tarea repetitiva y fácil de hacer de forma inconsistente.

Esta herramienta de script de ArcGIS Pro lo resuelve en una sola ejecución: a partir del código de un municipio, crea una nueva geodatabase con todas las capas recortadas y los ráster de terreno (DEM, pendiente y hillshade) listos para usar.

### Cómo funciona
1. Se crea una GDB de archivos nueva con el nombre del municipio, con un feature dataset llamado `AHT`. Su sistema de coordenadas se toma de la capa nacional de clima.
2. Se selecciona el límite del municipio en la capa nacional de municipios usando el código del municipio (`MpCodigo`).
3. La grilla nacional de planchas (de la escala elegida), la precipitación y el clima se recortan con ese límite.
4. El DEM nacional se recorta al municipio y se proyecta al sistema de coordenadas del dataset.
5. Con Spatial Analyst se generan la pendiente (porcentaje) y el hillshade a partir del DEM.
6. Se muestran mensajes de avance mientras se genera cada capa.

### Parámetros
| # | Parámetro | Descripción |
|---|-----------|-------------|
| 0 | GDB de insumos | GDB con las clases de entidad nacionales (límites, precipitación, clima, grillas de planchas) |
| 1 | Código del municipio | Código único del municipio en la capa nacional de límites |
| 2 | Nombre del municipio | Sin tildes ni caracteres especiales; se usa para nombrar los resultados |
| 3 | Escala de cartografía | Escala de la grilla nacional de planchas a usar |
| 4 | DEM nacional | Ráster DEM nacional de 12 m |
| 5 | Carpeta de salida | Donde se crea la GDB del municipio |

### Resultados
Una geodatabase `<MUNICIPIO>.gdb` que contiene:
- Feature dataset `AHT`: `Limite_<nombre>`, `Grilla_<nombre>`, `Precipitacion_<nombre>`, `Clima_<nombre>`.
- Ráster: `dem_<nombre>`, `slope_<nombre>`, `sombras_<nombre>` (hillshade).

### Estructura del repositorio
```
├── src/
│   └── 0_Prepara_insumos.py   # herramienta de script de ArcGIS Pro
├── requirements.txt
├── .gitignore
└── README.md
```

### Requisitos y uso
- ArcGIS Pro (incluye `arcpy`, `pandas` y `numpy`) con la extensión **Spatial Analyst**.
- Una GDB nacional de insumos organizada como el script espera (los feature datasets y nombres de capas están definidos al inicio del script).
- Agregar `src/0_Prepara_insumos.py` como herramienta de script en una toolbox con los seis parámetros anteriores y ejecutarla desde ArcGIS Pro.
- La GDB de salida no debe existir previamente en la carpeta de salida.

### Disponibilidad de datos
Los datos nacionales y las geodatabases generadas **no se incluyen**: son de uso restringido y/o muy pesados. Las entradas esperadas están descritas arriba.

### Notas
- Desarrollada para el flujo de trabajo de la Subdirección de Agrología.
- Autor: **Juan José Toro Yepes** · juantoro31296@gmail.com
