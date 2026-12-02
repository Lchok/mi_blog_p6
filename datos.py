import json
from pathlib import Path
from .modelos import Autor, Blog, Post

RUTA_DATOS = Path(__file__).resolve().parent.parent / 'posts.json'

def cargar_posts(ruta=RUTA_DATOS):
    archivo = Path(ruta)
    if not archivo.exists():
        return Blog()
    try:
        contenido = archivo.read_text(encoding='utf-8').strip()
        if not contenido:
            return Blog()
        datos = json.loads(contenido)
        if not isinstance(datos, list):
            print('Aviso: el JSON debe contener una lista. Se inicia vacío.')
            return Blog()
        posts, ids = [], set()
        for n, registro in enumerate(datos, 1):
            try:
                post = Post.from_dict(registro)
                if post.id in ids:
                    raise ValueError(f'ID duplicado: {post.id}')
                ids.add(post.id)
                posts.append(post)
            except (KeyError, TypeError, ValueError) as exc:
                print(f'Aviso: registro {n} omitido: {exc}')
        return Blog(posts)
    except (json.JSONDecodeError, OSError, UnicodeError) as exc:
        print(f'Aviso: no se pudo leer {archivo.name}: {exc}. Se inicia vacío.')
        return Blog()

def guardar_posts(blog, ruta=RUTA_DATOS):
    if not isinstance(blog, Blog):
        raise TypeError('Se esperaba una instancia de Blog.')
    archivo = Path(ruta)
    archivo.parent.mkdir(parents=True, exist_ok=True)
    temporal = archivo.with_suffix(archivo.suffix + '.tmp')
    temporal.write_text(json.dumps(blog.to_dict(), ensure_ascii=False, indent=4), encoding='utf-8')
    temporal.replace(archivo)
