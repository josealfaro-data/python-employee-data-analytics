import csv
import os

# =====================================================
# RUTAS DE ARCHIVOS
# =====================================================

archivo_entrada = "data/empleados.csv"
archivo_ranking = "reports/ranking_roles.csv"
archivo_estadisticas = "reports/estadisticas_roles.csv"

columnas_requeridas = ["name", "role", "skills"]

# Crear carpeta de reportes si no existe
os.makedirs("reports", exist_ok=True)

# =====================================================
# EQUIVALENCIAS PARA NORMALIZAR HABILIDADES
# =====================================================

equivalencias_habilidades = {
    "sql": "SQL",
    "python": "Python",
    "power bi": "Power BI",
    "aws": "AWS",
    "dax": "DAX",
    "tableau": "Tableau",
    "excel": "Excel"
}

# =====================================================
# LECTURA Y VALIDACION DEL ARCHIVO CSV
# =====================================================

estadisticas_roles = {}

registros_validos = 0
registros_invalidos = 0
habilidades_duplicadas = 0

try:
    with open(archivo_entrada, mode="r", encoding="utf-8-sig", newline="") as archivo:

        lector = csv.DictReader(archivo)

        if not lector.fieldnames:
            raise ValueError("El archivo CSV no contiene encabezados.")

        if not all(columna in lector.fieldnames for columna in columnas_requeridas):
            raise ValueError("Faltan columnas obligatorias en el CSV.")

        print("HABILIDADES NORMALIZADAS")

        for numero_fila, fila in enumerate(lector, start=2):

            nombre = (fila.get("name") or "").strip()
            puesto = (fila.get("role") or "").strip()
            habilidades_texto = (fila.get("skills") or "").strip()

            if not nombre or not puesto or not habilidades_texto:
                print(f"Fila {numero_fila}: registro excluido por campos vacíos.")
                registros_invalidos += 1
                continue

            habilidades = []
            habilidades_unicas = set()

            lista_habilidades = habilidades_texto.split("/")

            for habilidad in lista_habilidades:

                habilidad = habilidad.strip()

                if not habilidad:
                    continue

                clave = habilidad.casefold()

                habilidad_normalizada = equivalencias_habilidades.get(
                    clave,
                    habilidad.title()
                )

                clave_normalizada = habilidad_normalizada.casefold()

                if clave_normalizada not in habilidades_unicas:
                    habilidades_unicas.add(clave_normalizada)
                    habilidades.append(habilidad_normalizada)

                else:
                    habilidades_duplicadas += 1

            if not habilidades:
                print(f"Fila {numero_fila}: registro excluido por no tener habilidades válidas.")
                registros_invalidos += 1
                continue

            registros_validos += 1

            print(f"{nombre}: {' / '.join(habilidades)}")

            if puesto not in estadisticas_roles:
                estadisticas_roles[puesto] = {
                    "empleados": 0,
                    "total_habilidades": 0
                }

            estadisticas_roles[puesto]["empleados"] += 1
            estadisticas_roles[puesto]["total_habilidades"] += len(habilidades)

except FileNotFoundError:
    print(f"ERROR: No se encontró el archivo {archivo_entrada}.")
    exit()

except ValueError as error:
    print("ERROR:", error)
    exit()

# =====================================================
# RESUMEN DE VALIDACION
# =====================================================

print("\nRESUMEN DE VALIDACION")
print("Registros válidos:", registros_validos)
print("Registros excluidos:", registros_invalidos)
print("Habilidades duplicadas eliminadas:", habilidades_duplicadas)

# =====================================================
# ANALISIS DE ESTADISTICAS
# =====================================================

if not estadisticas_roles:

    print("\nNo hay empleados para analizar.")

    # Eliminar reportes anteriores para evitar datos desactualizados
    for archivo in [archivo_ranking, archivo_estadisticas]:

        if os.path.exists(archivo):
            os.remove(archivo)
            print("Reporte anterior eliminado:", archivo)

    print("No se generaron reportes nuevos.")

else:

    for puesto, datos in estadisticas_roles.items():

        promedio = datos["total_habilidades"] / datos["empleados"]

        datos["promedio_habilidades"] = round(promedio, 2)

    print("\nESTADISTICAS POR PUESTO")

    for puesto, datos in estadisticas_roles.items():
        print(puesto, datos)

    # =================================================
    # PUESTOS CON MAS EMPLEADOS
    # =================================================

    mayor_empleados = max(
        datos["empleados"]
        for datos in estadisticas_roles.values()
    )

    puestos_mayores = [
        puesto
        for puesto, datos in estadisticas_roles.items()
        if datos["empleados"] == mayor_empleados
    ]

    print("\nPUESTO(S) CON MAS EMPLEADOS")
    print("Cantidad de empleados:", mayor_empleados)
    print("Puestos:", puestos_mayores)

    # =================================================
    # PUESTOS CON MENOS EMPLEADOS
    # =================================================

    menor_empleados = min(
        datos["empleados"]
        for datos in estadisticas_roles.values()
    )

    puestos_menores = [
        puesto
        for puesto, datos in estadisticas_roles.items()
        if datos["empleados"] == menor_empleados
    ]

    print("\nPUESTO(S) CON MENOS EMPLEADOS")
    print("Cantidad de empleados:", menor_empleados)
    print("Puestos:", puestos_menores)

    # =================================================
    # RANKING DE PUESTOS
    # =================================================

    ranking_roles = sorted(
        estadisticas_roles.items(),
        key=lambda item: (
            item[1]["promedio_habilidades"],
            item[1]["empleados"]
        ),
        reverse=True
    )

    print("\nRANKING DE PUESTOS")

    for posicion, (puesto, datos) in enumerate(ranking_roles, start=1):

        print(
            posicion,
            puesto,
            "- Empleados:", datos["empleados"],
            "- Promedio de habilidades:", datos["promedio_habilidades"]
        )

    # =================================================
    # EXPORTAR RANKING A CSV
    # =================================================

    with open(archivo_ranking, mode="w", encoding="utf-8", newline="") as archivo:

        escritor = csv.writer(archivo)

        escritor.writerow([
            "posicion",
            "puesto",
            "empleados",
            "total_habilidades",
            "promedio_habilidades"
        ])

        for posicion, (puesto, datos) in enumerate(ranking_roles, start=1):

            escritor.writerow([
                posicion,
                puesto,
                datos["empleados"],
                datos["total_habilidades"],
                datos["promedio_habilidades"]
            ])

    print("\nReporte exportado correctamente:", archivo_ranking)

    # =================================================
    # EXPORTAR ESTADISTICAS A CSV
    # =================================================

    with open(archivo_estadisticas, mode="w", encoding="utf-8", newline="") as archivo:

        escritor = csv.writer(archivo)

        escritor.writerow([
            "puesto",
            "empleados",
            "total_habilidades",
            "promedio_habilidades"
        ])

        for puesto, datos in estadisticas_roles.items():

            escritor.writerow([
                puesto,
                datos["empleados"],
                datos["total_habilidades"],
                datos["promedio_habilidades"]
            ])

    print("Estadisticas exportadas correctamente:", archivo_estadisticas)
