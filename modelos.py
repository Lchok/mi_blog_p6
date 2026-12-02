from dataclasses import dataclass, field

ESTADOS_VALIDOS = ('borrador', 'publicado', 'archivado')

@dataclass
class Autor:
    nombre: str
    bio: str = ''
    especialidad: str = ''
    redes_sociales: list[str] = field(default_factory=list)

    def __post_init__(self):
        self.nombre = self.nombre.strip()
        if not self.nombre:
            raise ValueError('El nombre del autor es obligatorio.')
        self.bio = self.bio.strip()
        self.especialidad = self.especialidad.strip()
        self.redes_sociales = [x.strip() for x in self.redes_sociales if x.strip()]

    def to_dict(self):
        return {'nombre': self.nombre, 'bio': self.bio, 'especialidad': self.especialidad,
                'redes_sociales': list(self.redes_sociales)}

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            raise ValueError('Los datos del autor no son válidos.')
        redes = data.get('redes_sociales', [])
        return cls(str(data.get('nombre', '')), str(data.get('bio', '')),
                   str(data.get('especialidad', '')), redes if isinstance(redes, list) else [])

@dataclass
class Post:
    id: int
    titulo: str
    contenido: str
    autor: Autor
    tags: list[str] = field(default_factory=list)
    estado: str = 'borrador'

    def __post_init__(self):
        if not isinstance(self.id, int) or self.id < 1:
            raise ValueError('El ID debe ser un entero positivo.')
        self.titulo = self.titulo.strip()
        self.contenido = self.contenido.strip()
        if not self.titulo or not self.contenido:
            raise ValueError('El título y el contenido son obligatorios.')
        if not isinstance(self.autor, Autor):
            raise TypeError('El autor debe ser una instancia de Autor.')
        self.tags = list(dict.fromkeys(t.strip() for t in self.tags if isinstance(t, str) and t.strip()))
        self.estado = self.estado.strip().lower()
        if self.estado not in ESTADOS_VALIDOS:
            raise ValueError('Estado inválido.')

    def to_dict(self):
        return {'id': self.id, 'titulo': self.titulo, 'contenido': self.contenido,
                'autor': self.autor.to_dict(), 'tags': list(self.tags), 'estado': self.estado}

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            raise ValueError('El registro del post no es un objeto.')
        return cls(int(data['id']), str(data['titulo']), str(data['contenido']),
                   Autor.from_dict(data['autor']), data.get('tags', []), str(data.get('estado', 'borrador')))

class Blog:
    def __init__(self, posts=None):
        self.posts = []
        for post in posts or []:
            self.agregar_post(post)

    def listar_posts(self):
        return list(self.posts)

    def buscar_por_titulo(self, texto):
        texto = texto.strip().casefold()
        return [p for p in self.posts if texto and texto in p.titulo.casefold()]

    def filtrar_por_tag(self, tag):
        tag = tag.strip().casefold()
        return [p for p in self.posts if tag and any(tag == t.casefold() for t in p.tags)]

    def agregar_post(self, post):
        if not isinstance(post, Post):
            raise TypeError('Solo se pueden agregar objetos Post.')
        if any(p.id == post.id for p in self.posts):
            raise ValueError(f'Ya existe el ID {post.id}.')
        self.posts.append(post)

    def crear_post(self, titulo, contenido, autor, tags=None, estado='borrador'):
        nuevo = Post(max((p.id for p in self.posts), default=0) + 1, titulo, contenido, autor, tags or [], estado)
        self.agregar_post(nuevo)
        return nuevo

    def obtener_post(self, post_id):
        return next((p for p in self.posts if p.id == post_id), None)

    def validar_posts(self):
        errores, ids = [], set()
        for p in self.posts:
            if not isinstance(p, Post):
                errores.append('Se encontró un registro que no es Post.')
                continue
            if p.id in ids:
                errores.append(f'ID duplicado: {p.id}.')
            ids.add(p.id)
            if not p.titulo.strip() or not p.contenido.strip():
                errores.append(f'Post {p.id}: título o contenido vacío.')
            if not isinstance(p.autor, Autor) or not p.autor.nombre.strip():
                errores.append(f'Post {p.id}: autor inválido.')
            if p.estado not in ESTADOS_VALIDOS:
                errores.append(f'Post {p.id}: estado inválido.')
        return not errores, errores

    def to_dict(self):
        return [p.to_dict() for p in self.posts]

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, list):
            raise ValueError('El JSON debe contener una lista.')
        return cls([Post.from_dict(item) for item in data])
