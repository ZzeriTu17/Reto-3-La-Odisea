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
ARCHIVO_EMPLEABILIDAD_str = "Reto-3-La-Odisea/empleabilidad.json"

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


def fn_GuardarDatos_vo(produccion_lst, calidad_lst, mantenimientos_lst):
    with open(ARCHIVO_PRODUCCION_str, "w", encoding="utf-8") as fichero_file:
        json.dump(produccion_lst, fichero_file, indent=4, ensure_ascii=False)
    with open(ARCHIVO_CALIDAD_str, "w", encoding="utf-8") as fichero_file:
        json.dump(calidad_lst, fichero_file, indent=4, ensure_ascii=False)
    with open(ARCHIVO_MANTENIMIENTOS_str, "w", encoding="utf-8") as fichero_file:
        json.dump(mantenimientos_lst, fichero_file, indent=4, ensure_ascii=False)
    print("Datos guardados correctamente.")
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

    id_produccion_int = len(produccion_lst) + 1

    try:
        id_vehiculo_int = int(input("ID del vehículo: "))
        id_estacion_int = int(input("ID de la estación: "))
        id_operador_int = int(input("ID del operador: "))
        proceso_str = input("Proceso: ")
        tiempo_minutos_int = int(input("Tiempo del proceso en minutos: "))
    except ValueError:
        print("Introduce un número válido.")
        return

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
    
    id_control_int = len(calidad_lst) + 1

    try:
        id_componente_int = int(input("ID de la pieza: "))
        id_vehiculo_int = int(input("ID del vehiculo: "))
        id_operador_int = int(input("ID del operador: "))
        resultado_str = input("Resultado del control: ")
        descripcion_defecto_str = input("Que defecto tiene (si lo hay): ")
    except ValueError:
        print("Introduce un número válido.")
        return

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
    
    id_mantenimiento_int = len(mantenimientos_lst) + 1

    try:
        id_estacion_int = int(input("ID de la estación: "))
        tipo_mantenimiento_str = input("Tipo de manteniendo: ")
        fecha_str = input("Fecha: ")
        descripcion_str = input("Descripción del problema: ")
        estado_str = input("Estado (Pendiente, en proceso o solucionado): ")
    except ValueError:
        print("Introduce un número válido.")
        return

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


def fn_PreguntasEmpleabilidad_vo():

    """
    Prints con las preguntas (1. / 2. / etc.) 
    Prints con las respuestas (a,b,c) 

    Crear if/else con un contador que añada cada pregunta correcta 1 punto 
    
    Mostrarle al usuario su nota
    
    (Mostrar: "aprobado o suspendido")
    """
    contador_int = 0


    print("1. ¿Cuál es el orden ascendente correcto de los órganos jurisdiccionales laborales?\n") 

    print("a. Inspección de trabajo --> Juzgado de lo social --> Tribunal Constitucional\n") 

    print("b. Juzgado de lo Social --> Tribunal Supremo de Justicia --> Audiencia Nacional --> Tribunal Supremo\n") #CORRECTA

    print("c. Juzgado de Primera Instancia --> Audiencia Provincial --> Tribunal Supremo\n\n") 

    respuesta1 = str(input("Seleccione la respuesta correcta: "))

    if respuesta1 == "b":
        print("Respuesta correcta.")
        contador_int = contador_int + 1

    else:
        print("Respuesta incorrecta.")


    print("2. ¿Cuál de los siguientes derechos laborales tiene la consideración de derecho fundamental derivado de la Constitución y goza de protección reforzada?\n") 

    print("a. La libre sindicación, el derecho de huelga y el derecho de reunión.\n") #CORRECTA

    print("b. El derecho a la ocupación efectiva y a la promoción profesional.\n")

    print("c. El derecho a la desconexión digital.\n\n")

    respuesta2 = str(input("Seleccione la respuesta correcta: "))

    if respuesta2 == "a":
        print("Respuesta correcta.")
        contador_int = contador_int + 1

    else:
        print("Respuesta incorrecta.")




    print("3. ¿Qué contratos de trabajo son los únicos que pueden celebrarse válidamente de forma verbal según el art. 8 ET?\n")

    print("a. El contrato fijo discontinuo y el contrato de sustitución.\n")

    print("b. El contrato indefinido ordinario y el contrato por circunstancias de la producción a tiempo completo con duración inferior a 4 semanas.\n") #CORRECTA

    print("c. Todos los contratos cuyo salario no supere el SMI.\n\n")

    respuesta3 = str(input("Seleccione la respuesta correcta: "))

    if respuesta3 == "b":
        print("Respuesta correcta.")
        contador_int = contador_int + 1
    
    else:
        print("Respuesta incorrecta.")
        




    print("4. Si un joven firma un contrato de formación en alternancia de 2 años, cuál es el porcentaje máximo de jornada de trabajo efectivo que puede realizar el primer y segundo año?\n")

    print("a. Máximo 65/100 de la jornada el primer año y 85/100 el segundo año.\n") #CORRECTA

    print("b. Máximo 75/100 el primer año y 80/100 el segundo.\n")

    print("c. Máximo 80/100 el primero y 90/100 el segundo año.\n\n")

    respuesta4 = str(input("Seleccione la respuesta correcta: "))

    if respuesta4 == "a":
        print("Respuesta correcta.")
        contador_int = contador_int + 1
        
    else:
        print("Respuesta incorrecta.")




    print("5. ¿En qué único supuesto puede embargarse la cuantía correspondiente al SMI?\n")

    print("a. Para pagar deudas tributarias con Hacienda o multas de tráfico.\n")

    print("b. Para pagar pensiones alimenticias de los hijos o del cónyuge en separaciones o divorcios.\n") #CORRECTA

    print("c. Para saldar préstamos hipotecarios impagados.\n\n")

    respuesta5 = str(input("Seleccione la respuesta correcta: "))

    if respuesta5 == "b":
        print("Respuesta correcta.")
        contador_int = contador_int + 1
        
    else:
        print("Respuesta incorrecta.")



    print("6. ¿Cuántos días naturales se liquidan en la nómina de un trabajador de remuneración mensual y cuándo no es necesario que el trabajador firme la nómina?\n")

    print("a. 30 días naturales, en todos los meses. No requiere firma cuando el salario abona mediante transferencia bancaria.\n") #CORRECTA

    print("b. Se liquidan 30 días naturales y solo se deja de firmar si se paga en efectivo.\n")

    print("c. Se deben liquidar los días del mes (28, 30, 31), y se debe firmar siempre aunque sea por transferencia bancaria.\n\n")

    respuesta6 = str(input("Seleccione la respuesta correcta: "))

    if respuesta6 == "a":
        print("Respuesta correcta.")
        contador_int = contador_int + 1
        
    else:
        print("Respuesta incorrecta.")
    
    if contador_int >= 3:
        print("Cuestionario aprobado. Tu nota es: ", contador_int , "/ 6")

    else:
        print("Cuestionario suspendido. Tu nota es: ", contador_int , "/ 6")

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
                cowsay.ghostbusters("correr Estadísticas y sostenibilidad")
            case "9":
                fn_GuardarDatos_vo(produccion_lst, calidad_lst, mantenimientos_lst)
            case "10":
                fn_PreguntasEmpleabilidad_vo()                
            case "0":
                cowsay.meow("Adios!")
                break
            case _:
                print("Introduce un número valido.")

fn_main_()