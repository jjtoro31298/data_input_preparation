#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# ---------------------------------------------------------------------------
# EN: ArcGIS Pro script tool that prepares the inputs of ONE municipality for
#     the Homogeneous Land Areas (AHT) process, starting from national data.
#     It creates a new file geodatabase named after the municipality, with a
#     feature dataset "AHT" containing the clipped municipal boundary, map-sheet
#     grid, precipitation and climate layers, and, in the geodatabase, the
#     clipped DEM (projected), slope (percent rise) and hillshade rasters.
#     Parameters: (0) national inputs geodatabase, (1) municipality code,
#     (2) municipality name (no accents), (3) cartography scale of the grid,
#     (4) national DEM raster, (5) output folder.
#     Requires the Spatial Analyst extension (slope and hillshade).
#
# ES: Herramienta de script de ArcGIS Pro que prepara los insumos de UN
#     municipio para el proceso de Áreas Homogéneas de Tierras (AHT), a partir
#     de información nacional. Crea una GDB nueva con el nombre del municipio,
#     con un feature dataset "AHT" que contiene el límite municipal, la grilla
#     de planchas, la precipitación y el clima recortados, y, en la GDB, el
#     DEM recortado (y proyectado), la pendiente (en porcentaje) y el hillshade.
#     Parámetros: (0) GDB nacional de insumos, (1) código del municipio,
#     (2) nombre del municipio (sin tildes), (3) escala de la cartografía de la
#     grilla, (4) ráster DEM nacional, (5) carpeta de salida.
#     Requiere la extensión Spatial Analyst (pendiente y hillshade).
# ---------------------------------------------------------------------------

import warnings
warnings.filterwarnings('ignore')

# Import arcpy module
import arcpy
import os
import pandas as pd
import numpy as np
import re


import unicodedata
import time

#Rutas

#Ruta de la carpeta donde se almacenan los datos de insumos (ejemplo generico; en la herramienta las rutas se reciben como parametros)
#Folder where the input data are stored (generic example; the tool receives the paths as parameters)
ruta_insumos = r'C:\RUTA_CARPETA_DATOS\INSUMOS\\'

ruta_gdb_insumos = arcpy.GetParameterAsText(0) #######parámetro

capa_precipitacion = f'{ruta_gdb_insumos}\\PRECIPITACION\\Precipitacion'
capa_municipios = f'{ruta_gdb_insumos}\\Limites_Entidades_Territoriales\\Munpio'

codigo_mpio = arcpy.GetParameterAsText(1) #######parametro a pedir
codigo_mpio = codigo_mpio.strip()
name_mpio = arcpy.GetParameterAsText(2) #######parametro a pedir
name_mpio = name_mpio.strip()
name_mpio = name_mpio.replace(' ', '_')

tipo_carto = arcpy.GetParameterAsText(3) #######parametro a pedir
capa_grilla = f'{ruta_gdb_insumos}\\Carto2020\\Carto{tipo_carto}'

capa_clima = f'{ruta_gdb_insumos}\\CLIMA\\CLIMA_NACIONAL_25K_V6'

capa_dem = arcpy.GetParameterAsText(4)



ruta_save = arcpy.GetParameterAsText(5) #######parametro a pedir
name_gdb_nueva = f'{name_mpio.upper()}.gdb'

nombre_feature_dataset = "AHT"
ruta_feature_dataset = f"{ruta_save}\\{name_gdb_nueva}\\{nombre_feature_dataset}"


#Primero se crea la GDB donde se pondrán insumos
arcpy.CreateFileGDB_management(ruta_save, name_gdb_nueva)
#Crea Feature dataset
# nombre_sistema_coordenadas = 4686
# sr = arcpy.SpatialReference(nombre_sistema_coordenadas)
# sr = arcpy.SpatialReference("MAGNA-SIRGAS Origen Nacional")
#Toma el sistema de referencia de la capa clima
sr = arcpy.Describe(capa_clima).spatialReference

arcpy.CreateFeatureDataset_management(out_dataset_path=f"{ruta_save}\\{name_gdb_nueva}",
                                    out_name=nombre_feature_dataset,
                                    spatial_reference=sr)
    
ruta_nueva_gdb = f'{ruta_save}\\{name_gdb_nueva}\\'

#Selecciona polígono de mpio
expresion_seleccion = f"MpCodigo = '{codigo_mpio}'"
ruta_out = f'{ruta_feature_dataset}\\Limite_{name_mpio}'

print('Genera límite municipal')
arcpy.AddMessage(u"\n\nGenera límite municipal\n")
if not arcpy.Exists(ruta_out):
    Limite_Junio_2024 = arcpy.analysis.Select(in_features=capa_municipios, out_feature_class=ruta_out, where_clause=expresion_seleccion)
else:
    Limite_Junio_2024 = ruta_out

# Clip a la grilla con polígono municipio
print('Genera grilla')
arcpy.AddMessage(u"\n\nGenera grilla\n")
ruta_out_grilla = f'{ruta_feature_dataset}\\Grilla_{name_mpio}'
if not arcpy.Exists(ruta_out_grilla):  
    Grilla = arcpy.analysis.Clip(in_features=capa_grilla, clip_features=Limite_Junio_2024, out_feature_class=ruta_out_grilla)


# Clip a la capa de precipitación con polígono municipio
print('Genera precipitacion')
arcpy.AddMessage(u"\n\nGenera precipitacion\n")
ruta_out_precipitacion = f'{ruta_feature_dataset}\\Precipitacion_{name_mpio}'
if not arcpy.Exists(ruta_out_precipitacion):
    Precipitacion = arcpy.analysis.Clip(in_features=capa_precipitacion, clip_features=Limite_Junio_2024, out_feature_class=ruta_out_precipitacion)


# Clip a la capa de clima con polígono municipio
print('Genera clima')
arcpy.AddMessage(u"\n\nGenera clima\n")
ruta_out_clima= f'{ruta_feature_dataset}\\Clima_{name_mpio}'
if not arcpy.Exists(ruta_out_clima):
    clima_v6 = arcpy.analysis.Clip(in_features=capa_clima, clip_features=Limite_Junio_2024, out_feature_class=ruta_out_clima)

#Recorta el ráster
print('Corta dem')
arcpy.AddMessage(u"\n\nCorta dem\n")
arcpy.MakeFeatureLayer_management(Limite_Junio_2024, "mpio_layer")
ruta_out_raster= f'{ruta_nueva_gdb}\\dem_{name_mpio}'
ruta_clip_memoria = "in_memory\\dem_clip"

if not arcpy.Exists(ruta_out_raster):
    #primero generar el clip
    clipped_raster = arcpy.management.Clip(
        in_raster=capa_dem,
        rectangle="#",
        out_raster=ruta_clip_memoria,
        in_template_dataset="mpio_layer",
        nodata_value="0",
        clipping_geometry="ClippingGeometry",
        maintain_clipping_extent="NO_MAINTAIN_EXTENT"
    )

    #Se proyecta ráster al Sistema proyectado Origen Único Nacional
    dem = arcpy.management.ProjectRaster(
        in_raster=clipped_raster,
        out_raster=ruta_out_raster,
        out_coor_system=sr,
        resampling_type="NEAREST"
    )
else:
    dem = ruta_out_raster


#Genera slope
arcpy.AddMessage(u"\n\nGenera slope\n")
print('Genera slope')
ruta_out_slope = f'{ruta_nueva_gdb}\\slope_{name_mpio}'
slope_3_ = arcpy.sa.Slope(dem, "PERCENT_RISE", 1, "PLANAR", "METER")
slope_3_.save(ruta_out_slope)


#Genera Hillshade
arcpy.AddMessage(u"\n\nGenera sombras\n")
print('Genera sombras')
ruta_out_hillshade = f'{ruta_nueva_gdb}\\sombras_{name_mpio}'
sombras = arcpy.sa.Hillshade(dem, 315, 45, "NO_SHADOWS", 1)
sombras.save(ruta_out_hillshade)


arcpy.AddMessage(u"\n\nFinalizado exitosamente!\n")