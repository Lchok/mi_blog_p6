from blog.datos import cargar_posts
from blog.interfaz import ejecutar_menu

def main():
    blog = cargar_posts()
    print(f'Se cargaron {len(blog.listar_posts())} publicaciones.')
    ejecutar_menu(blog)

if __name__ == '__main__':
    main()
