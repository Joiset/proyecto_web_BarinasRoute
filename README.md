### BarinasRoute - Plataforma de Gestión de Movilidad Urbana

**Asignatura:** Desarrollo de Aplicaciones I  

**Estudiante:** Edgarlyn Parra 

**Sección:** FS-01

**Profesor:** Rafael Barrios  

---

### Metodología de Desarrollo en V (Ciclo de Vida y Estrategia de Pruebas)

La metodología en V es un modelo de desarrollo secuencial donde cada fase de diseño y especificación (rama descendente) se corresponde directamente con un nivel de pruebas (rama ascendente), teniendo a la codificación como el punto de inflexión.

```markdown


```text
[ Análisis de Requisitos ]  ---------------------------->  [ Pruebas de Aceptación ]
          \                                                               /
   [ Análisis del Sistema ]  --------------------------->  [ Pruebas de Sistema ]
             \                                                           /
      [ Diseño de Software ]  -------------------------->  [ Pruebas de Integración ]
                \                                                        /
         [ Diseño de Módulos ]  ------------------------>  [ Pruebas Unitarias ]
                   \                                                    /
                    -------------> [ CODIFICACIÓN ] <-----

```
### 1. Análisis de Requisitos (Requirement Gathering)
Fase inicial donde se identificaron las necesidades del usuario. Se documentan los requerimientos funcionales, historias de usuario y la matriz de trazabilidad. Su fase de prueba asociada son las Pruebas de Aceptación, encargadas de confirmar que el sistema resuelva los problemas existentes.

Se abordó la desinformación en el transporte de Barinas mediante historias de usuario: consulta de paradas por referencias populares y reporte de incidencias viales. La prueba de aceptación verifica que el ciudadano encuentre opciones de ruta hacia puntos clave (como el Razetti o la UNELLEZ) de forma intuitiva.

### 2. Análisis del Sistema (System Analysis)

Traducción de los requisitos del usuario a especificaciones técnicas y operativas del software, definiendo límites del sistema, casos de uso y diagramas de flujo. Se vincula con las Pruebas del Sistema, las cuales validan el comportamiento global de la aplicación de extremo a extremo.

En BarinasRoute Se delimitaron las reglas funcionales: radio máximo de 1.2 km para paradas cercanas (fórmula de Haversine) y flujo de estados del reporte (pendiente, aprobado, rechazado). La prueba de sistema comprueba el flujo global: reporte en mapa, aprobación en Django Admin y visualización pública de la alerta.   

### 3. Diseño de Software / Arquitectura (Software Design)

Definición de la arquitectura tecnológica general: estructura modular desacoplada en Django, persistencia en base de datos relacional y contenedorización de servicios con Docker. Se asocia con las Pruebas de Integración, destinadas a comprobar la comunicación correcta entre los módulos del sistema y servicios externos. En BarinasRoute, se adoptó el patrón arquitectónico MVT de Django encapsulado en Docker y comunicado con la biblioteca Leaflet.js a través de endpoints JSON (/api/buscar/, /api/reportar/, /api/reportes-activos/), verificando mediante pruebas la correcta comunicación asíncrona entre las solicitudes del frontend en JavaScript y las respuestas del backend en Python sin bloqueos de seguridad.

### 4. Diseño de Módulos (Module Design)

Se refiere a la especificación técnica de bajo nivel de las clases, funciones, esquemas de tablas y algoritmos internos, cuya exactitud aislada se comprueba a través de las Pruebas Unitarias; en BarinasRoute, implicó estructurar las entidades del ORM con campos geoespaciales precisos (latitud y longitud), definir el enrutamiento en urls.py y programar la función matemática de Haversine en views.py, garantizando mediante pruebas unitarias la precisión del cálculo trigonométrico de distancias y la correcta integridad de los datos almacenados.   

### Punto de Inflexión: Codificación (Coding)

Es la fase práctica donde las especificaciones teóricas de diseño se traducen en código fuente limpio bajo control de versiones; en BarinasRoute, representó la implementación en Python 3 sobre Django, la construcción visual de interfaces en HTML y Bootstrap, la automatización del esquema mediante migraciones de base de datos, la carga de datos iniciales con sembrar_datos.py y el rastreo de cambios en Git.

### Despliegue Local con Docker

#### 1. Clonar el repositorio:
```bash
git clone [https://github.com/Joiset/proyecto_web_BarinasRoute.git](https://github.com/Joiset/proyecto_web_BarinasRoute.git)
cd proyecto_web_BarinasRoute
```

#### 2. Instalar dependencias del frontend (Vite.js):
```bash
cd frontend
npm install
cd ..
```

#### 3. Construir la imagen del proyecto:
```bash
docker compose build
```

#### 4. Ejecutar migraciones de la base de datos:
```bash
docker compose run --rm web python manage.py migrate
```

#### 5. Crear usuario administrador:
```bash
docker compose run --rm web python manage.py createsuperuser
```

#### 6. Iniciar el servidor:
```bash
docker compose up
```

Una vez iniciado el contenedor, la aplicación estará disponible en tu navegador en:  
**http://localhost:8000**


