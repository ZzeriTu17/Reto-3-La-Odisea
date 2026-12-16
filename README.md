# Kbyte SL — Plataforma Integral de Gestión Industrial 4.0

Solución tecnológica desarrollada para **Kbyte SL** orientada a digitalizar, trazar y optimizar la fabricación de componentes y el ensamblaje de vehículos en sus distintas plantas internacionales. El sistema unifica la captación de datos a pie de línea, la persistencia ligera en archivos estructurados, el diseño de una base de datos relacional multi-sede, una interfaz web con simulaciones de planta y herramientas de formación y atención internacional.

---

## Visión General: De los Problemas de Planta a la Solución Digital

En lugar de herramientas aisladas, el proyecto resuelve de forma conectada las necesidades reales de los **6 responsables clave de la empresa**:

| Responsable | Área | Problema Detectado | Solución Implementada en el Proyecto |
| :--- | :--- | :--- | :--- |
| **Javier** | Sistemas | Datos dispersos entre sedes y falta de historial relacional global. | Modelo conceptual (18 entidades) y base de datos relacional normalizada en 3FN (23 tablas) preparada para despliegue multi-sede en la nube. |
| **Pablo** | Producción | Necesidad inmediata de registrar cientos de piezas, defectos e inventario sin sistemas pesados, y operatividad desde EE. UU. | Aplicativo de consola en Python (`Programa Principal.py`) con persistencia inmediata en 7 ficheros JSON y entorno portable (`venv` + `requirements.txt`). |
| **Lucía** | Ingeniería de Procesos | Dificultad para visualizar el flujo de componentes y detectar cuellos de botella en línea. | Web corporativa (`index.html`) con 3 simulaciones animadas interactivas del proceso productivo y configurador visual de vehículos. |
| **Mari Carmen** | Recursos Humanos | Dudas frecuentes de la plantilla sobre normativa laboral, contratos, salarios y Seguridad Social. | Juego digital interactivo tipo test (6 preguntas con puntuación automática y calificación final) integrado en Python. |
| **Oihan** | Digitalización y Sostenibilidad | Adaptación a procesos sostenibles y definición de arquitectura Cloud/Edge e Industria 4.0. | Estrategia de Economía Circular (7 Rs, ecodiseño y vehículo eléctrico) y arquitectura IT/OT con jerarquía Mist -> Fog -> Edge -> Cloud. |
| **Alain** | Comercial Internacional | Avalancha de consultas, reclamaciones y peticiones desordenadas desde países anglófonos. | Portal internacional en inglés con cuestionario diagnóstico de 30 preguntas (`cuestionario.html`), 8 FAQs interactivas, contacto y podcast. |

---

## Soluciones Desarrolladas por Persona

### 1. Javier — Responsable de Sistemas
> **Reto:** *"Necesitamos un sistema que permita consultar rápidamente el historial de producción, generar informes y relacionar calidad, turnos y mantenimiento desde fábricas en distintos países."*

* **Diseño Conceptual (`conceptual.mmd`):** Modelado completo Entidad-Relación con **18 entidades** que cubren toda la operativa industrial: estructura multi-fábrica (`Proyecto`, `Fabrica`, `Estacion_trabajo`), personal y turnos (`Operador`, `Turno`, relación ternaria `Asigna turno`), planes e intervenciones de mantenimiento, ingeniería de procesos (`Proceso`, `Fase`), proveedores, trazabilidad unitaria de piezas (`Tipo_componente`, `Componente_unidad`), ensamblaje de coches (`Modelo_vehiculo`, `Vehiculo`) y control de calidad (`Prueba_aptitud`, `Control_calidad`, `Defecto`).
* **Modelo Relacional en Tercera Forma Normal (3FN):** Transformación del esquema conceptual en **23 tablas relacionales** (incorporando las tablas intermedias de las relaciones `N:M` y la ternaria `N:M:P`), eliminando redundancias y garantizando la integridad referencial mediante claves primarias, foráneas y restricciones `UNIQUE` y `NULL` justificadas (como intervenciones correctivas sin plan previo o componentes aún en almacén).
* **Preparación Multi-Sede:** Estructura diseñada para alojarse en la nube y permitir el acceso concurrente desde todas las plantas internacionales de Kbyte SL.

---

### 2. Pablo — Supervisor de Producción
> **Reto:** *"Cada día llegan cientos de componentes a la línea y necesitamos registrar entradas, controlar defectos e inventario de forma ligera e inmediata, además de permitir que la fábrica de EE. UU. introduzca datos con Python."*

* **Aplicativo Central de Planta (`Programa Principal.py`):** Menú interactivo de consola que permite a los operarios y supervisores operar en tiempo real sin necesidad de esperar al despliegue completo de servidores:
  1. Consulta de plantilla y puestos asignados (`empleados.json`).
  2. Supervisión del estado de las estaciones de trabajo: *Operativa*, *Funcionamiento precario* o *Fuera de línea* (`estaciones.json`).
  3. Control de stock disponible y mínimos por proveedor (`inventario.json`).
  4. Registro de operaciones de fabricación y tiempos (`produccion.json`).
  5. Inspección y registro de piezas aptas o defectuosas (`calidad.json`).
  6. Gestión y trazabilidad de vehículos ensamblados (`vehiculos.json`).
  7. Registro de averías y tareas de mantenimiento en estación (`mantenimientos.json`).
  8. Visualización de estadísticas de producción, calidad y sostenibilidad.
  9. Guardado y carga persistente de todos los datos en disco.
  10. Despedida visual en terminal mediante arte ASCII con la librería **`cowsay`**.
* **Portabilidad Internacional (EE. UU. / Multi-equipo):** Configuración de entorno virtual aislado (`venv`), control de exclusiones en `.gitignore` y archivo `requirements.txt` congelado para replicar el entorno en cualquier planta con un solo comando.

---

### 3. Lucía — Ingeniera de Procesos
> **Reto:** *"Me gustaría ver una simulación animada en una página web donde se observe el flujo de piezas y las estaciones de trabajo para detectar cuellos de botella o fallos."*

* **Simulaciones Animadas de Línea (`index.html` + `estilos.css`):** Desarrollo de una interfaz web *responsive* que incluye **3 animaciones interactivas** programadas mediante la *Web Animations API* de JavaScript:
  1. **Transporte del vehículo:** Simulación del desplazamiento del coche a lo largo de la línea de producción.
  2. **Montaje secuencial de piezas:** Animación sincronizada por tiempos de ensamblaje de componentes.
  3. **Cabina de pintura:** Transición dinámica de acabado sobre la carrocería.
* **Visualización de Producto y Proceso:** Presentación del flujo de fabricación en 6 etapas, catálogo de modelos (**Smart Basic**, **Smart Sport**, **Smart Electric**) y un **configurador interactivo** donde el usuario personaliza las características del vehículo en tiempo real.

---

### 4. Mari Carmen — Directora de Recursos Humanos
> **Reto:** *"Muchos trabajadores tienen dudas sobre la normativa laboral (tiempos de trabajo, leyes, tipos de contratos) y quiero un juego digital dinámico para toda la empresa."*

* **Juego Digital de Empleabilidad (`Programa Principal.py` — Opción 10):** Módulo interactivo integrado en el sistema de planta para que cualquier trabajador pueda repasar la normativa laboral de forma práctica:
  * **Estructura del test:** 6 preguntas tipo test con tres opciones (`a`, `b`, `c`) repartidas equitativamente entre tres bloques clave: **relación laboral**, **contrato de trabajo** y **salario y Seguridad Social**.
  * **Evaluación automática:** Contador en tiempo real que suma 1 punto por acierto y muestra al finalizar la nota sobre 6 junto con el veredicto de **`Aprobado`** (3 o más puntos) o **`Suspendido`** (menos de 3 puntos).

---

### 5. Oihan — Responsable de Digitalización y Sostenibilidad
> **Reto:** *"Queremos adaptar nuestros procesos industriales para ser más sostenibles y definir cómo trabajar en la nube y aplicar las Tecnologías Habilitadoras Digitales (THD)."*

* **Transición hacia la Economía Circular y Ecodiseño:**
  * Abandono del modelo lineal (*extraer -> fabricar -> consumir -> desechar*) en favor de las **7 Rs** y la **Producción Limpia**.
  * Aplicación de estrategias de **ecodiseño** (reducción de piezas innecesarias, facilidad de desmontaje/reciclaje), prioridad a la **descarbonización**, eliminación del papel en taller y apuesta por la movilidad eléctrica (**Smart Electric**), documentado en la web (`#sostenibilidad`) y monitorizado desde las estadísticas del sistema.
* **Arquitectura Digital IT/OT y Cloud-Edge:**
  * **Integración bidireccional IT/OT:** Ingeniería envía instrucciones y tolerancias a las consolas de planta (IT -> OT) y cada puesto devuelve tiempos, mediciones y estado de estación al sistema central (OT -> IT).
  * **Jerarquía de datos completa:** Captación física en sensores (**Mist**), agrupación en red local (**Fog**), validación instantánea sin latencia en el terminal de puesto (**Edge** con Python) y consolidación histórica multi-fábrica en la nube (**Cloud**).
  * **Aplicación de THD:** Uso de **IIoT**, **Big Data** (análisis de cuellos de botella y defectos por lote/proveedor) y **Sistemas Ciberfísicos** para garantizar la trazabilidad unitaria de cada vehículo.

---

### 6. Alain — Responsable Comercial
> **Reto:** *"Recibo multitud de mensajes con dudas y reclamaciones difíciles de gestionar; necesitamos un canal digital estructurado en inglés para clientes de países anglófonos."*

* **Portal de Atención Internacional en Inglés (`index.html` y `cuestionario.html`):**
  1. **Cuestionario Diagnóstico de 30 Preguntas (`cuestionario.html`):** Formulario web estructurado con validaciones obligatorias que combina escalas numéricas (1–10), opciones múltiples y cajas de justificación para recoger de forma sistemática incidencias, tiempos de respuesta y mejoras solicitadas por los clientes.
  2. **8 FAQs Interactivas (`index.html`):** Respuestas claras en inglés a las 8 consultas más habituales (acceso multidispositivo, errores de formulario, estado de producción, tickets de soporte, tiempos de respuesta y seguridad de cuentas) para reducir la carga de mensajes entrantes.
  3. **Podcast Corporativo (`multimedia/podcast.mp3`):** Audio integrado en la web para comunicar novedades y procesos de fabricación a clientes internacionales.
  4. **Formulario Rápido de Contacto Comercial:** Canal directo en inglés para solicitar información sobre modelos específicos.

---

## Estructura del Repositorio

```text
Reto-3-La-Odisea/
├── Programa Principal.py    # Aplicación central de consola (producción, calidad, mantenimiento y test laboral)
├── requirements.txt         # Dependencias del proyecto (cowsay) para réplica inmediata
├── .gitignore               # Exclusión de entorno virtual (venv/), cachés y configuración local
├── conceptual.mmd           # Diagrama Entidad-Relación (18 entidades y cardinalidades) en Mermaid
├── index.html               # Web corporativa: simulaciones animadas, configurador, sostenibilidad e inglés
├── cuestionario.html        # Formulario internacional de diagnóstico en inglés (30 preguntas)
├── estilos.css              # Hoja de estilos responsive del portal web
├── empleados.json           # Registro de operarios, puestos, turnos y estaciones asignadas
├── estaciones.json          # Estado operativo e instrucciones de cada puesto de la línea
├── inventario.json          # Stock disponible, mínimos y proveedores de componentes
├── produccion.json          # Historial de operaciones y tiempos registrados en planta
├── calidad.json             # Resultados de inspecciones, mediciones y defectos detectados
├── vehiculos.json           # Unidades ensambladas y trazabilidad de componentes montados
└── mantenimientos.json      # Parte de intervenciones preventivas y correctivas por estación
```

---

## Instalación y Ejecución

Para ejecutar la aplicación de planta en cualquier equipo de forma aislada, sigue estos pasos desde la terminal en la carpeta raíz del proyecto:

1. **Clonar el repositorio y entrar en el directorio:**
   ```bash
   git clone <url-del-repositorio>
   cd <carpeta-del-proyecto>
   ```

2. **Crear el entorno virtual:**
   ```bash
   python -m venv venv
   ```

3. **Activar el entorno virtual según el sistema operativo:**
   * **Windows (PowerShell):**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   * **Windows (CMD):**
     ```cmd
     venv\Scripts\activate
     ```
   * **Linux / macOS:**
     ```bash
     source venv/bin/activate
     ```

4. **Instalar las dependencias necesarias:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Ejecutar el programa principal:**
   ```bash
   python "Programa Principal.py"
   ```

6. **Abrir la plataforma web:**
   Abrir el archivo `index.html` en cualquier navegador web (o mediante un servidor local como *Live Server*) para acceder a las simulaciones de planta, el configurador de vehículos y el cuestionario internacional (`cuestionario.html`).

---

## Equipo de Desarrollo y Participación

Proyecto desarrollado de forma conjunta y colaborativa por los **3 integrantes del equipo** de **Kbyte SL**, trabajando todos de manera transversal en el diseño, desarrollo, pruebas y documentación de cada una de las partes del sistema (base de datos, aplicación en Python, plataforma web, digitalización y atención internacional):

* **Iker** (`@Iker665`)
* **Uhaitz** (`@ZzeriTu17`)
* **Claudia** (`@Claudia2627`)