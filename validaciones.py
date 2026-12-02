from .modelos import ESTADOS_VALIDOS

def pedir_texto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print('Este campo es obligatorio.')

def pedir_tags():
    entrada = input('Etiquetas separadas por coma: ')
    return list(dict.fromkeys(x.strip() for x in entrada.split(',') if x.strip()))

def pedir_estado():
    while True:
        estado = input('Estado (borrador/publicado/archivado) [borrador]: ').strip().lower() or 'borrador'
        if estado in ESTADOS_VALIDOS:
            return estado
        print('Estado no válido.')
