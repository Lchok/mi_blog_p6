from .datos import guardar_posts
from .modelos import Autor, Blog
from .validaciones import pedir_estado, pedir_tags, pedir_texto

def mostrar_posts(posts):
    if not posts:
        print('\nNo se encontraron publicaciones.')
        return
    for p in posts:
        print('\n' + '-' * 55)
        print(f'ID: {p.id} | Estado: {p.estado}')
        print(f'Título: {p.titulo}\nAutor: {p.autor.nombre}')
        print(f'Etiquetas: {", ".join(p.tags) if p.tags else "Sin etiquetas"}')
        print(f'Contenido: {p.contenido}')

def crear_post_desde_consola(blog):
    print('\n--- Nueva publicación ---')
    titulo = pedir_texto('Título: ')
    contenido = pedir_texto('Contenido: ')
    nombre = pedir_texto('Nombre del autor: ')
    bio = input('Biografía (opcional): ').strip()
    especialidad = input('Especialidad (opcional): ').strip()
    redes = input('Redes sociales separadas por coma (opcional): ')
    autor = Autor(nombre, bio, especialidad, [x.strip() for x in redes.split(',') if x.strip()])
    post = blog.crear_post(titulo, contenido, autor, pedir_tags(), pedir_estado())
    print(f'Publicación creada. ID: {post.id}')

def ejecutar_menu(blog):
    while True:
        print('\n========== SISTEMA DE BLOG ==========')
        print('1. Listar publicaciones\n2. Buscar por título\n3. Filtrar por etiqueta')
        print('4. Crear publicación\n5. Validar publicaciones\n6. Guardar en JSON\n7. Salir')
        opcion = input('Seleccioná una opción: ').strip()
        try:
            if opcion == '1':
                mostrar_posts(blog.listar_posts())
            elif opcion == '2':
                mostrar_posts(blog.buscar_por_titulo(pedir_texto('Texto a buscar: ')))
            elif opcion == '3':
                mostrar_posts(blog.filtrar_por_tag(pedir_texto('Etiqueta: ')))
            elif opcion == '4':
                crear_post_desde_consola(blog)
            elif opcion == '5':
                ok, errores = blog.validar_posts()
                print('Validación correcta.' if ok else '\n'.join(errores))
            elif opcion == '6':
                guardar_posts(blog)
                print('Datos guardados en posts.json.')
            elif opcion == '7':
                guardar_posts(blog)
                print('Datos guardados. ¡Hasta luego!')
                break
            else:
                print('Opción inválida. Elegí del 1 al 7.')
        except (ValueError, TypeError) as exc:
            print(f'No se pudo completar la operación: {exc}')
