## 3Print QuicklyD
### Proyecto orientador para practicar uso de CRUD y diseno de software

#### Estructuracion del proyecto en Arquitectura por capas - Separacion de responsabilidades

Se opto por desarollar el programa con el fin de aprender y practicar la estructuracion de un CRUD convencional utilizando Python + FastAPI con Bootstrap y PostrgreSQL como motor de bases de datos. Ademas se utilizara Docker, Git y Argon2-JWT para el empaquetamiento (Api, Bases de datos, volumenes), control de versiones y hasheo de contraseñas-autenticacion de usuario respectivamente.

### Estructura general del proyecto

- **app**: Contiene el codigo fuente de la aplicacion.
- **uploads**: Almacena archivos que suben los usuarios.
- **requeriments.txt**: Define las dependencias nececarias para trabajar con Python.
- **Compose.yaml**: Configuracion y administracion de los contenedores.
- **.gitignore**: Define que archivos no se incluiran al repositorio.
- **README.md**: Documentacion del proyecto.

### Estructura por capas 
#### Por orden de construccion:

1. **models**: Modelo de los datos, es donde se difine la **estructura que representan las entidades de la base de datos**(Como tipo de variable, si es una llave primaria, etc) se hace uso de sqlalchemy ORM.
2. **schemas**: Contiene la estructura o representacion logica de las entidades a nivel funcional o de la aplicacion como **comportamientos y metodos orientado a las Reglas de validaciones para los datos del CRUD**. Usamos las validaciones con **pydantic** para establecer reglas a los datos.
3. **services**: Reglas de negocio de la aplicacion, comprobacion de condiciones, forma en que se guardan y se prepara la informacion para ser guardada. Se encarga de las operaciones en la base de datos y de la logica de negocio, **contiene las funciones para el CRUD**.
4. **routers**: Rutas y endpoints, tendran las responsabilidades por funcionalidades separadas. Son los que **reciben las solicitudes HTTP del cliente y determinana que funcion del CRUD se ejecuta para devolver una respuesta** por medio de metodos HTTP (GET, POST, PUT, DELETE).

 **static**: Carpeta contiene archivos que utilizamos para darle apariencia y comportamiento a nuestra aplicación, como estilos en css, scripts js, imagenes. Es el comportamiento estatico de la app para controlar solamente la apariencia general.
- **templates**: Plantillas o vistas desarolladas en HTML con jinja2 y Bootstrap.
- **core**: Centraliza la configuracion y variables del entorno.

## Descripcion del proyecto

 3Print QuicklyD es una aplicación web orientada a la gestión de pedidos y servicios de impresión 3D. Su objetivo es ofrecer una plataforma donde los usuarios puedan explorar un catálogo de modelos disponibles, consultar sus características, precios y tiempos estimados de impresión, así como solicitar cotizaciones para la fabricación de diseños personalizados.

La plataforma permitirá a los clientes registrarse e iniciar sesión para gestionar sus solicitudes, adjuntar archivos de referencia y consultar el estado de sus pedidos.

### El sistema contempla dos modalidades de servicio:

* Catálogo de productos: visualización de modelos disponibles para impresión, incluyendo imágenes, descripciones, materiales, precios y tiempos estimados de fabricación.

* Impresiones personalizadas: formulario de solicitud de cotización donde los usuarios podrán describir sus requerimientos, especificar dimensiones, cantidades, materiales y colores, además de adjuntar archivos de referencia en formatos como SVG, PNG, JPG, STL, OBJ y 3MF.

Las solicitudes serán recibidas por un administrador, quien podrá revisar los requerimientos, establecer cotizaciones y actualizar el estado de los pedidos.

### Objetivos

Desarrollar una aplicación web para la gestión de servicios de impresión 3D.

Implementar un sistema de registro y autenticación de usuarios.

Construir un catálogo de productos con información sobre precios y tiempos de impresión.

Permitir la creación y administración de solicitudes de impresión personalizadas.

Implementar la carga y almacenamiento de archivos adjuntos.

Gestionar el seguimiento y los estados de los pedidos.

Aplicar buenas prácticas de desarrollo mediante una arquitectura modular y separación de responsabilidades.

Implementar Docker para facilitar la configuración y ejecución del entorno de desarrollo.

### Alcance inicial

La primera versión contempla:

1. Registro e inicio de sesión de usuarios.

2. Catálogo de productos de impresión 3D.

3. Gestión de productos.

4. Solicitudes de cotización personalizada.

5. Carga de archivos de referencia.

6. Administración y seguimiento de pedidos.

7. Persistencia de información en PostgreSQL.

8. Ejecución del entorno mediante Docker Compose.

## Diseño de datos 

### Categoria

id | nombre | descripcion | activo | fecha_creacion fecha_actualizacion

id: int, primary_key, index = True
nombre: str(50), nulleable = False, unique = True
descripcion: str(255), nulleable = True
activo: bool, nulleable = False, default = True
fecha_creacion: datetime, DateTime(timezone=True),nulleable = False, default = func.now()
fecha_actualizacion: datetime,DateTime(timezone=True), nulleable = False, default = func.now(), 

### Producto

id | nombre | stock | precio | descripcion | activo | categoria_id | fecha_creacion | fecha_actualizacion 

id: int, primary_key, index = True
nombre: str(100), nulleable = False
stock: int, nulleable = False, default = 0
precio: Decimal, nulleable = False, decimal_places = 2
descripcion: str(255), nulleable = True
activo: bool, nulleable = False, default = True
categoria_id: int, foreign_key = "Categoria.id"
fecha_creacion: datetime, DateTime(timezone=True), nulleable = False, default = func.now()
fecha_actualizacion: datetime, DateTime(timezone=True), nulleable = False, default = func.now()

### Usuarios
id | nombre | email |email_verificable | password | telefono | activo | fecha_registro | fecha_actualizacion | rol

id: int, primary_key, index = True, autoincrement = True
nombre: str(100), nulleable = False
email: str(100), nulleable = False, unique = True
email_verificable: bool, nulleable = False, default = False
password_hash: str(255), nulleable = False
telefono: str(20), nulleable = True
activo: bool, nulleable = False, default = True
fecha_registro: datetime, DateTime(timezone=True), nulleable = False, default = func.now()
fecha_actualizacion: datetime, DateTime(timezone=True), nulleable = False, default = func.now()
rol: str(20), nulleable = False, default = "cliente",
server_default = "cliente",

### Verificacion de correo
id | usuario_id | codigo | fecha_expiracion | fecha_creacion | utilizado |
id: int, primary_key, index = True, autoincrement = True
usuario_id: int, foreign_key = "Usuarios.id", nulleable = False
codigo_hash: str(255), nulleable = False
fecha_expiracion: datetime, DateTime(timezone=True), nulleable = False,
funcion = lambda: datetime.now(timezone.utc) + timedelta(minutes=5)
fecha_creacion: datetime, DateTime(timezone=True), nulleable = False, default = func.now()
utilizado: bool, nulleable = False, default = False


### Arquitectura del sistema

3Print QuicklyD utiliza una arquitectura cliente-servidor compuesta por tres componentes principales:
```mermaid
flowchart TD
    Cliente["<b>CLIENTE</b><br/>Página Web<br/>Frontend"]
    Servidor["<b>SERVIDOR</b><br/>FastAPI (Backend)<br/>• Routers<br/>• Schemas<br/>• Services<br/>• Models"]
    DB[("<b>BASE DE DATOS</b><br/>PostgreSQL<br/>• Usuarios<br/>• Categorías<br/>• Productos<br/>• Cotizaciones")]

    Cliente -->|"HTTP / HTTPS<br/>JSON"| Servidor
    Servidor -->|"SQLAlchemy<br/>SQL"| DB
```