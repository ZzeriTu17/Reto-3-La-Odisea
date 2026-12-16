import cowsay
import json

ARCHIVO_TRABAJADORES_str = "Reto-3-La-Odisea/empleados.json"
ARCHIVO_ESTACIONES_str = "Reto-3-La-Odisea/estaciones.json"
ARCHIVO_INVENTARIO_str = "Reto-3-La-Odisea/inventario.json"
ARCHIVO_PRODUCCION_str = "Reto-3-La-Odisea/produccion.json"
ARCHIVO_CALIDAD_str = "Reto-3-La-Odisea/calidad.json"
ARCHIVO_VEHICULOS_str = "Reto-3-La-Odisea/vehiculos.json"
ARCHIVO_MANTENIMIENTOS_str = "Reto-3-La-Odisea/mantenimientos.json"
ARCHIVO_SOSTENIBILIDAD_str = "Reto-3-La-Odisea/sostenibilidad.json"

def fn_CargarDatos_lst(archivo_str):
    """Carga los datos de un JSON.

    Args:
        archivo_str (str): Ruta del archivo JSON.

    Returns:
        list: Lista con los datos cargados o vacía si hay un error.
    """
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


def fn_GuardarDatos_vo(produccion_lst, calidad_lst, mantenimientos_lst):
    """Guarda los datos de producción, calidad y mantenimiento en archivos JSON.

    Args:
        produccion_lst (list): Lista de registros de producción.
        calidad_lst (list): Lista de registros de calidad.
        mantenimientos_lst (list): Lista de registros de mantenimiento.

    Returns:
        None: No devuelve ningún valor.
    """
    with open(ARCHIVO_PRODUCCION_str, "w", encoding="utf-8") as fichero_file:
        json.dump(produccion_lst, fichero_file, indent=4, ensure_ascii=False)
    with open(ARCHIVO_CALIDAD_str, "w", encoding="utf-8") as fichero_file:
        json.dump(calidad_lst, fichero_file, indent=4, ensure_ascii=False)
    with open(ARCHIVO_MANTENIMIENTOS_str, "w", encoding="utf-8") as fichero_file:
        json.dump(mantenimientos_lst, fichero_file, indent=4, ensure_ascii=False)
    print("Datos guardados correctamente.")
    return


def fn_MostrarTrabajadores_vo(trabajadores_lst):
    """Muestra los trabajadores registrados.

    Args:
        trabajadores_lst (list): Lista de trabajadores.

    Returns:
        None: No devuelve ningún valor.
    """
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
    """Muestra las estaciones de trabajo y sus procesos.

    Args:
        estaciones_lst (list): Lista de estaciones.

    Returns:
        None: No devuelve ningún valor.
    """

    if len(estaciones_lst) == 0:
        print("No hay estaciones")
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
    """Muestra las piezas disponibles en el inventario.

    Args:
        inventario_lst (list): Lista de componentes del inventario.

    Returns:
        None: No devuelve ningún valor.
    """

    if len(inventario_lst) == 0:
        print("No hay piezas")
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


def fn_RegistrarProduccion_vo(produccion_lst):
    """Registra una operación de fabricación.

    Args:
        produccion_lst (list): Lista de registros de producción.

    Returns:
        list: Lista actualizada de registros de producción.
    """

    id_produccion_int = len(produccion_lst) + 1

    try:
        id_vehiculo_int = int(input("ID del vehículo: "))
        id_estacion_int = int(input("ID de la estación: "))
        id_operador_int = int(input("ID del operador: "))
        proceso_str = input("Proceso: ")
        tiempo_minutos_int = int(input("Tiempo del proceso en minutos: "))
    except ValueError:
        print("Introduce un número válido.")
        return produccion_lst

    produccion_dict = {
        "id_produccion": id_produccion_int,
        "id_vehiculo": id_vehiculo_int,
        "id_estacion": id_estacion_int,
        "id_operador": id_operador_int,
        "proceso": proceso_str,
        "tiempo_minutos": tiempo_minutos_int
    }

    produccion_lst.append(produccion_dict)

    print("Registro añadido")

    return produccion_lst



def fn_ControlCalidad_vo(calidad_lst):
    """Registra una inspección de calidad de una pieza.

    Args:
        calidad_lst (list): Lista de registros de calidad.

    Returns:
        list: Lista actualizada de registros de calidad.
    """
    id_control_int = len(calidad_lst) + 1

    try:
        id_componente_int = int(input("ID de la pieza: "))
        id_vehiculo_int = int(input("ID del vehiculo: "))
        id_operador_int = int(input("ID del operador: "))
        resultado_str = input("Resultado del control: ")
        descripcion_defecto_str = input("Que defecto tiene (si lo hay): ")
    except ValueError:
        print("Introduce un número válido.")
        return calidad_lst

    calidad_dict = {
        "id_control": id_control_int,
        "id_componente": id_componente_int,
        "id_vehiculo": id_vehiculo_int,
        "id_operador": id_operador_int,
        "resultado": resultado_str,
        "descripcion_defecto": descripcion_defecto_str
    }

    calidad_lst.append(calidad_dict)

    print("Registro añadido")

    return calidad_lst


def fn_GestionarVehiculos_vo(vehiculos_lst):
    """Muestra los vehículos registrados y sus componentes.

    Args:
        vehiculos_lst (list): Lista de vehículos.

    Returns:
        None: No devuelve ningún valor.
    """
    if len(vehiculos_lst) == 0:
        print("No hay vehiculos")
        return

    for vehiculo_dict in vehiculos_lst:
        print(
            str(vehiculo_dict["id_vehiculo"]) + " | "
            + vehiculo_dict["modelo"] + " | "
            + vehiculo_dict["estado"] + " | "
            + str(vehiculo_dict["componentes_montados"]) + " | "
        )
    return

def fn_Mantenimiento_vo(mantenimientos_lst):
    """Registra un mantenimiento de una estación de trabajo.

    Args:
        mantenimientos_lst (list): Lista de registros de mantenimiento.

    Returns:
        list: Lista actualizada de registros de mantenimiento.
    """
    id_mantenimiento_int = len(mantenimientos_lst) + 1

    try:
        id_estacion_int = int(input("ID de la estación: "))
        tipo_mantenimiento_str = input("Tipo de manteniendo: ")
        fecha_str = input("Fecha: ")
        descripcion_str = input("Descripción del problema: ")
        estado_str = input("Estado (Pendiente, en proceso o solucionado): ")
    except ValueError:
        print("Introduce un número válido.")
        return mantenimientos_lst

    mantenimiento_dict = {
        "id_mantenimiento": id_mantenimiento_int,
        "id_estacion": id_estacion_int,
        "tipo_mantenimiento": tipo_mantenimiento_str,
        "fecha": fecha_str,
        "descripcion": descripcion_str,
        "estado": estado_str,
    }

    mantenimientos_lst.append(mantenimiento_dict)

    print("Registro añadido")

    return mantenimientos_lst


def fn_EstadisticasSostenibilidad_vo(vehiculos_lst, calidad_lst, mantenimientos_lst, sostenibilidad_lst, produccion_lst, trabajadores_lst, estaciones_lst):
    """Muestra estadísticas y relaciona datos de diferentes archivos JSON.

    Args:
        vehiculos_lst (list): Lista de vehículos.
        calidad_lst (list): Lista de inspecciones de calidad.
        mantenimientos_lst (list): Lista de mantenimientos.
        sostenibilidad_lst (list): Lista de datos de sostenibilidad.
        produccion_lst (list): Lista de registros de producción.
        trabajadores_lst (list): Lista de trabajadores.
        estaciones_lst (list): Lista de estaciones.

    Returns:
        None: No devuelve ningún valor.
    """

    vehiculos_terminados_int = 0

    for vehiculo_dict in vehiculos_lst:
        if vehiculo_dict["estado"] == "Terminado":
            vehiculos_terminados_int += 1

    print("\nPRODUCCIÓN")
    print("Vehículos registrados:", len(vehiculos_lst))
    print("Vehículos terminados:", vehiculos_terminados_int)
    print("Operaciones registradas:", len(produccion_lst))

    print("\nDETALLE DE PRODUCCIÓN")

    for produccion_dict in produccion_lst:
        modelo_str = "No encontrado"
        trabajador_str = "No encontrado"
        estacion_str = "No encontrada"

        for vehiculo_dict in vehiculos_lst:
            if produccion_dict["id_vehiculo"] == vehiculo_dict["id_vehiculo"]:
                modelo_str = vehiculo_dict["modelo"]

        for trabajador_dict in trabajadores_lst:
            if produccion_dict["id_operador"] == trabajador_dict["id_operador"]:
                trabajador_str = trabajador_dict["nombre"] + " " + trabajador_dict["apellidos"]

        for estacion_dict in estaciones_lst:
            if produccion_dict["id_estacion"] == estacion_dict["id_estacion"]:
                estacion_str = estacion_dict["nombre"]

        print("Vehículo:", modelo_str)
        print("Trabajador:", trabajador_str)
        print("Estación:", estacion_str)
        print("Proceso:", produccion_dict["proceso"])
        print("Tiempo:", produccion_dict["tiempo_minutos"], "minutos")
        print("-----------------------------")

    piezas_defectuosas_int = 0

    for calidad_dict in calidad_lst:
        if calidad_dict["resultado"] == "Defectuosa":
            piezas_defectuosas_int += 1

    print("\nCALIDAD")
    print("Inspecciones realizadas:", len(calidad_lst))
    print("Piezas defectuosas:", piezas_defectuosas_int)

    print("\nDETALLE DE INSPECCIONES")

    for calidad_dict in calidad_lst:
        modelo_str = "No encontrado"

        for vehiculo_dict in vehiculos_lst:
            if calidad_dict["id_vehiculo"] == vehiculo_dict["id_vehiculo"]:
                modelo_str = vehiculo_dict["modelo"]

        print("Pieza:", calidad_dict["id_componente"])
        print("Vehículo:", modelo_str)
        print("Resultado:", calidad_dict["resultado"])
        print("-----------------------------")

    mantenimientos_pendientes_int = 0

    for mantenimiento_dict in mantenimientos_lst:
        if mantenimiento_dict["estado"] == "Pendiente":
            mantenimientos_pendientes_int += 1

    print("\nMANTENIMIENTO")
    print("Mantenimientos registrados:", len(mantenimientos_lst))
    print("Mantenimientos pendientes:", mantenimientos_pendientes_int)

    print("\nDETALLE DE MANTENIMIENTOS")

    for mantenimiento_dict in mantenimientos_lst:
        nombre_estacion_str = "No encontrada"

        for estacion_dict in estaciones_lst:
            if mantenimiento_dict["id_estacion"] == estacion_dict["id_estacion"]:
                nombre_estacion_str = estacion_dict["nombre"]

        print("Estación:", nombre_estacion_str)
        print("Tipo:", mantenimiento_dict["tipo_mantenimiento"])
        print("Descripción:", mantenimiento_dict["descripcion"])
        print("Estado:", mantenimiento_dict["estado"])
        print("-----------------------------")

    print("\nSOSTENIBILIDAD")

    if len(sostenibilidad_lst) == 0:
        print("No hay datos de sostenibilidad registrados.")
    else:
        for sostenibilidad_dict in sostenibilidad_lst:
            print("Consumo energético:", sostenibilidad_dict["consumo_energetico"], "kWh")
            print("Residuos generados:", sostenibilidad_dict["residuos"], "kg")
            print("Materiales reutilizados:", sostenibilidad_dict["materiales_reutilizados"], "kg")

    return



def fn_QuizEmpleabilidad_vo():
    """Realiza un quiz sobre empleabilidad y muestra la puntuación final.

    Returns:
        None: No devuelve ningún valor.
    """
    contador_int = 0

    print("\n================================")
    print("       QUIZ DE EMPLEABILIDAD")
    print("================================")
    print("Responde a las siguientes 6 preguntas.")
    print("Cada respuesta correcta suma 1 punto.\n")

    print("1. ¿Cuál es el orden ascendente correcto de los órganos jurisdiccionales laborales?\n")
    print("a. Inspección de trabajo --> Juzgado de lo social --> Tribunal Constitucional")
    print("b. Juzgado de lo Social --> Tribunal Superior de Justicia --> Audiencia Nacional --> Tribunal Supremo")
    print("c. Juzgado de Primera Instancia --> Audiencia Provincial --> Tribunal Supremo")

    respuesta1_str = input("Seleccione la respuesta: ").lower()

    match respuesta1_str:
        case "b":
            print("Respuesta correcta.")
            contador_int += 1
        case "a" | "c":
            print("Respuesta incorrecta.")
        case _:
            print("Respuesta no válida.")


    print("\n2. ¿Cuál de los siguientes derechos laborales es un derecho fundamental?\n")
    print("a. La libre sindicación y el derecho de huelga.")
    print("b. El derecho a la ocupación efectiva.")
    print("c. El derecho a la desconexión digital.")

    respuesta2_str = input("Seleccione la respuesta: ").lower()

    match respuesta2_str:
        case "a":
            print("Respuesta correcta.")
            contador_int += 1
        case "b" | "c":
            print("Respuesta incorrecta.")
        case _:
            print("Respuesta no válida.")


    print("\n3. ¿Qué contratos pueden celebrarse válidamente de forma verbal según el Estatuto de los Trabajadores?\n")
    print("a. El contrato fijo discontinuo y el contrato de sustitución.")
    print("b. El contrato indefinido ordinario y el contrato por circunstancias de la producción a tiempo completo inferior a 4 semanas.")
    print("c. Todos los contratos cuyo salario no supere el SMI.")

    respuesta3_str = input("Seleccione la respuesta: ").lower()

    match respuesta3_str:
        case "b":
            print("Respuesta correcta.")
            contador_int += 1
        case "a" | "c":
            print("Respuesta incorrecta.")
        case _:
            print("Respuesta no válida.")


    print("\n4. ¿Qué porcentaje máximo de jornada efectiva se permite en un contrato de formación en alternancia?\n")
    print("a. 65% el primer año y 85% el segundo.")
    print("b. 75% el primer año y 80% el segundo.")
    print("c. 80% el primer año y 90% el segundo.")

    respuesta4_str = input("Seleccione la respuesta: ").lower()

    match respuesta4_str:
        case "a":
            print("Respuesta correcta.")
            contador_int += 1
        case "b" | "c":
            print("Respuesta incorrecta.")
        case _:
            print("Respuesta no válida.")


    print("\n5. ¿En qué supuesto puede embargarse la cuantía correspondiente al SMI?\n")
    print("a. Para pagar deudas tributarias.")
    print("b. Para pagar pensiones alimenticias de los hijos o del cónyuge.")
    print("c. Para pagar préstamos hipotecarios.")

    respuesta5_str = input("Seleccione la respuesta: ").lower()

    match respuesta5_str:
        case "b":
            print("Respuesta correcta.")
            contador_int += 1
        case "a" | "c":
            print("Respuesta incorrecta.")
        case _:
            print("Respuesta no válida.")


    print("\n6. ¿Cuántos días naturales se liquidan en la nómina de un trabajador con remuneración mensual?\n")
    print("a. 30 días naturales en todos los meses.")
    print("b. Los días que tenga cada mes.")
    print("c. Siempre 31 días.")

    respuesta6_str = input("Seleccione la respuesta: ").lower()

    match respuesta6_str:
        case "a":
            print("Respuesta correcta.")
            contador_int += 1
        case "b" | "c":
            print("Respuesta incorrecta.")
        case _:
            print("Respuesta no válida.")


    print("\n================================")
    print("          RESULTADO")
    print("================================")
    print("Respuestas correctas:", contador_int, "/ 6")

    if contador_int >= 3:
        print("¡Enhorabuena! Has aprobado el quiz.")
    else:
        print("No has aprobado. ¡Sigue practicando!")

    return

#==============================================
def fn_main_():
    """Carga los datos y ejecuta el menú principal del programa.

    Returns:
        None: No devuelve ningún valor.
    """
    trabajadores_lst = fn_CargarDatos_lst(ARCHIVO_TRABAJADORES_str)
    estaciones_lst = fn_CargarDatos_lst(ARCHIVO_ESTACIONES_str)
    inventario_lst = fn_CargarDatos_lst(ARCHIVO_INVENTARIO_str)
    produccion_lst = fn_CargarDatos_lst(ARCHIVO_PRODUCCION_str)
    calidad_lst = fn_CargarDatos_lst(ARCHIVO_CALIDAD_str)
    vehiculos_lst = fn_CargarDatos_lst(ARCHIVO_VEHICULOS_str)
    mantenimientos_lst = fn_CargarDatos_lst(ARCHIVO_MANTENIMIENTOS_str)
    sostenibilidad_lst = fn_CargarDatos_lst(ARCHIVO_SOSTENIBILIDAD_str)

    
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
        print("10. Quiz de empleabilidad")
        print("0. Salir")

        try:
            opcion_int = input("Elige una opción. \n")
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
                produccion_lst = fn_RegistrarProduccion_vo(produccion_lst)
            case "5":
                calidad_lst = fn_ControlCalidad_vo(calidad_lst)
            case "6":
                fn_GestionarVehiculos_vo(vehiculos_lst)
            case "7":
                mantenimientos_lst = fn_Mantenimiento_vo(mantenimientos_lst)
            case "8":
                fn_EstadisticasSostenibilidad_vo(
                    vehiculos_lst,
                    calidad_lst,
                    mantenimientos_lst,
                    sostenibilidad_lst,
                    produccion_lst,
                    trabajadores_lst,
                    estaciones_lst
                )
            case "9":
                fn_GuardarDatos_vo(produccion_lst, calidad_lst, mantenimientos_lst)
            case "10":
                fn_QuizEmpleabilidad_vo()               
            case "0":
                cowsay.fox("Adios!")
                break
            case _:
                print("Introduce un número valido.")

fn_main_()