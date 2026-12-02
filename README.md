# Sistema de gestión de blog — POO y JSON

Aplicación de consola en Python para administrar publicaciones mediante Programación Orientada a Objetos y persistencia en JSON.

## Requisitos
- Python 3.10 o superior.
- No necesita instalar dependencias externas.

## Ejecutar en Windows
1. Descomprimí el paquete.
2. Abrí CMD o PowerShell dentro de la carpeta `sistema_blog_modular`.
3. Ejecutá `py main.py` (o `python main.py`).

## Menú
1. Listar publicaciones.
2. Buscar por título (sin distinguir mayúsculas/minúsculas).
3. Filtrar por etiqueta (sin distinguir mayúsculas/minúsculas).
4. Crear publicación.
5. Validar publicaciones.
6. Guardar en JSON.
7. Guardar y salir.

Los posts se cargan automáticamente al iniciar y se guardan al salir.

## Clases
- `Autor`: nombre, biografía, especialidad y redes sociales.
- `Post`: ID, título, contenido, etiquetas, estado y una instancia de `Autor` (composición).
- `Blog`: administra objetos `Post`; lista, busca, filtra, crea, valida y obtiene publicaciones.

Estados permitidos: `borrador`, `publicado`, `archivado`.

## Estructura
```text
sistema_blog_modular/
├── main.py
├── README.md
├── posts.json
├── tests/test_blog.py
└── blog/
    ├── __init__.py
    ├── modelos.py
    ├── datos.py
    ├── interfaz.py
    └── validaciones.py
```

## Persistencia
`blog/datos.py` serializa mediante `to_dict()` y reconstruye objetos con `from_dict()`. Si el archivo no existe o está vacío, inicia sin publicaciones. Si hay JSON inválido o registros incompletos, avisa y omite los registros dañados sin detener el programa.

## Pruebas automáticas
Desde la carpeta del proyecto: `py -m unittest discover -s tests -v`.

## Actualizar el repositorio GitHub existente
El contenido de este paquete está destinado a la carpeta `sistema_blog_modular` del repositorio `https://github.com/Lchok/mi_blog`. Hacé una copia de seguridad antes de reemplazar los archivos existentes.
