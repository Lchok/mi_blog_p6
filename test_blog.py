import json
import tempfile
import unittest
from pathlib import Path
from blog.modelos import Autor, Blog, Post
from blog.datos import cargar_posts, guardar_posts

class BlogTests(unittest.TestCase):
    def setUp(self):
        self.autor = Autor('Ada', 'Bio', 'Python', ['@ada'])
        self.blog = Blog([Post(1, 'Python inicial', 'Contenido', self.autor, ['Python'], 'publicado')])

    def test_busqueda_case_insensitive(self):
        self.assertEqual(len(self.blog.buscar_por_titulo('PYTHON')), 1)

    def test_filtro_tag_case_insensitive(self):
        self.assertEqual(len(self.blog.filtrar_por_tag('python')), 1)

    def test_composicion(self):
        self.assertIsInstance(self.blog.obtener_post(1).autor, Autor)

    def test_crear_post(self):
        self.assertEqual(self.blog.crear_post('Otro', 'Texto', self.autor).id, 2)

    def test_guardar_y_cargar(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'posts.json'
            guardar_posts(self.blog, path)
            loaded = cargar_posts(path)
            self.assertEqual(loaded.obtener_post(1).autor.nombre, 'Ada')

    def test_json_roto(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'posts.json'
            path.write_text('{ roto', encoding='utf-8')
            self.assertEqual(len(cargar_posts(path).posts), 0)

    def test_registro_incompleto(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'posts.json'
            path.write_text(json.dumps([{'id': 1}]), encoding='utf-8')
            self.assertEqual(len(cargar_posts(path).posts), 0)

    def test_validacion(self):
        self.assertTrue(self.blog.validar_posts()[0])

if __name__ == '__main__':
    unittest.main()
