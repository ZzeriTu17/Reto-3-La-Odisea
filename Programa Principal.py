import cowsay
import json

ARCHIVO_TRABAJADORES_str = "empleados.json"
ARCHIVO_ESTACIONES_str = "estaciones.json"
ARCHIVO_INVENTARIO_str = "inventario.json"
ARCHIVO_PRODUCCION_str = "produccion.json"
ARCHIVO_CALIDAD_str = "calidad.json"
ARCHIVO_VEHICULOS_str = "vehiculos.json"
ARCHIVO_MANTENIMIENTOS_str = "mantenimientos.json"
ARCHIVO_SOSTENIBILIDAD_str = "sostenibilidad.json"
ARCHIVO_EMPLEABILIDAD_str = "empleabilidad.json"

def fn_CargarDatos_lst(archivo_str):
    try:
        with open(archivo_str, "r", encoding="utf-8") as fichero_file:
            datos_lst = json.load(fichero_file)
            return datos_lst
    except FileNotFoundError:
        print("No existe este archivo")
        return []
    except json.JSONDecodeError:
        print("Este archivo no tiene JSON")
        return []

def fn_GuardarDatos_vo ():
    with open(ARCHIVO_PRODUCCION_str, "w", encoding="utf-8") as fichero_file:
        json.dump(produccion_lst, fichero_file, indent=4, ensure_ascii=False)
    with open(ARCHIVO_CALIDAD_str, "w", encoding="utf-8") as fichero_file:
        json.dump(calidad_lst, fichero_file, indent=4, ensure_ascii=False)
    with open(ARCHIVO_MANTENIMIENTOS_str, "w", encoding="utf-8") as fichero_file:
        json.dump(mantenimientos_lst, fichero_file, indent=4, ensure_ascii=False)

    return

def fn_MostrarTrabajadores_vo(trabajadores_lst):

    if len(trabajadores_lst) == 0:
        print("No hay trabajadores")
        return

    for trabajador_dict in trabajadores_lst:
        print(
            str(trabajador_dict["id_operador"]) + " | "
            + trabajador_dict["nombre"] + " | "
            + trabajador_dict["apellidos"] + " | "
            + trabajador_dict["puesto"] + " | "
            + trabajador_dict["turno"] + " | "
            + str(trabajador_dict["id_estacion"]) + " | "
        )
    return


def fn_MostrarEstaciones_vo(estaciones_lst):

    if len(estaciones_lst) == 0:
        print("No hay trabajadores")
        return

    for estacion_dict in estaciones_lst:
        print(
            str(estacion_dict["id_estacion"]) + " | "
            + estacion_dict["nombre"] + " | "
            + estacion_dict["estado"] + " | "
            + estacion_dict["proceso"] + " | "
            + estacion_dict["instrucciones"] + " | "
        )
    return

def fn_MostrarInventario_vo(inventario_lst):

    if len(inventario_lst) == 0:
        print("No hay trabajadores")
        return

    for pieza_dict in inventario_lst:
        print(
            str(pieza_dict["id_componente"]) + " | "
            + pieza_dict["nombre"] + " | "
            + str(pieza_dict["cantidad"]) + " | "
            + str(pieza_dict["stock_minimo"]) + " | "
            + pieza_dict["proveedor"] + " | "
        )
    return

#==============================================
def fn_main_():
    
    trabajadores_lst = fn_CargarDatos_lst(ARCHIVO_TRABAJADORES_str)
    estaciones_lst = fn_CargarDatos_lst(ARCHIVO_ESTACIONES_str)
    inventario_lst = fn_CargarDatos_lst(ARCHIVO_INVENTARIO_str)
    produccion_lst = fn_CargarDatos_lst(ARCHIVO_PRODUCCION_str)
    calidad_lst = fn_CargarDatos_lst(ARCHIVO_CALIDAD_str)
    vehiculos_lst = fn_CargarDatos_lst(ARCHIVO_VEHICULOS_str)
    mantenimientos_lst = fn_CargarDatos_lst(ARCHIVO_MANTENIMIENTOS_str)
    sostenibilidad_lst = fn_CargarDatos_lst(ARCHIVO_SOSTENIBILIDAD_str)
    preguntas_empleabilidad_lst = fn_CargarDatos_lst(ARCHIVO_EMPLEABILIDAD_str)

    # estados_estaciones_set = set()

    # for estacion_dict in estaciones_lst:
    #     estados_estaciones_set.update(estacion_dict["Estado"])
    
    while True:
        print("\n|||====================|||")
        print("|||     Kbyte SL       |||")
        print("|||====================|||")
        print("1. Gestión de trabajadores y turnos") # Operador, Turno, Estacion_Trabajo
        print("2. Consulta de estaciones y procesos") # Fábrica, Estacion_trabajo, Proceso
        print("3. Gestión de componentes e inventario") # Proveedor, tipo_componente, componente_unidad
        print("4. Registro de producción y tiempos") # 	Registro_produccion, Proceso, Vehículo, Operador
        print("5. Control de calidad y piezas defectuosas") # Control_calidad, componente_unidad
        print("6. Gestión de vehículos") # Vehículo, componente_unidad, Registro_produccion
        print("7. Mantenimiento de estaciones") # Mantenimiento, Estacion_trabajo
        print("8. Estadísticas y sostenibilidad")
        print("9. Guardar y cargar")
        print("10. Juego de empleabilidad")
        print("0. Salir")

        try:
            opcion_int = input("Elige una opción. 1\n")
        except ValueError:
            print("Intruduce un número valido.")
            continue

        match opcion_int:
            case "1":
                fn_MostrarTrabajadores_vo(trabajadores_lst)
            case "2":
                fn_MostrarEstaciones_vo(estaciones_lst)
            case "3":
                fn_MostrarInventario_vo(inventario_lst)
            case "4":
                cowsay.cheese("correr Registro de produucción")
            case "5":
                cowsay.daemon("correr Control de calidad")
            case "6":
                cowsay.dragon("correr Gestión de vehiculos")
            case "7":
                cowsay.fox("correr Mantenimiento de estaciones")
            case "8":
                cowsay.ghostbusters("correr Estadísticas y sostenibilidad")
            case "9":
                cowsay.kitty("correr Guardar y cargar")
            case "10":
                cowsay.milk("Correr Juego de empleabilidad")
            case "0":
                # salir
                cowsay.meow("Adios!")
                break
            case _:
                print("Introduce un número valido.")
                
fn_main_()