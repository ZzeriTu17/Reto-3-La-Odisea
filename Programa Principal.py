import cowsay









#==============================================
def fn_main_():
    
    # trabajadores_lst = fn_CargarDatos_lst(ARCHIVO_TRABAJADORES_str)
    # turnos_lst = fn_CargarDatos_lst(ARCHIVO_TURNOS_str)

    # fabricas_lst = fn_CargarDatos_lst(ARCHIVO_FABRICAS_str)
    # estaciones_lst = fn_CargarDatos_lst(ARCHIVO_ESTACIONES_str)
    # procesos_lst = fn_CargarDatos_lst(ARCHIVO_PROCESOS_str)

    # proveedores_lst = fn_CargarDatos_lst(ARCHIVO_PROVEEDORES_str)
    # tipos_componentes_lst = fn_CargarDatos_lst(ARCHIVO_TIPOS_COMPONENTES_str)
    # componentes_lst = fn_CargarDatos_lst(ARCHIVO_COMPONENTES_str)

    # produccion_lst = fn_CargarDatos_lst(ARCHIVO_PRODUCCION_str)
    # controles_calidad_lst = fn_CargarDatos_lst(ARCHIVO_CALIDAD_str)

    # vehiculos_lst = fn_CargarDatos_lst(ARCHIVO_VEHICULOS_str)
    # mantenimientos_lst = fn_CargarDatos_lst(ARCHIVO_MANTENIMIENTOS_str)

    # estados_estaciones_set = set()

    # for estacion_dict in estaciones_lst:
    #     estados_estaciones_set.update(estacion_dict["Estado"])
    
    while True:
        print("|||====================|||")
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
            opcion_int = input("Elige una opción.")
        except ValueError:
            print("Intruduce un número valido.")
            continue

        match opcion_int:
            case "1":
                cowsay.cow("correr Gestion de trabajadores")
            case "2":
                cowsay.beavis("correr Consulta de estaciones")
            case "3":
                cowsay.trex("correr Gestión de componentes")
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