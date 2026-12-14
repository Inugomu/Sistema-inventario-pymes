from datos.modelos.categoria import Categoria
from auxiliares.datos_inventario import mensaje_error

def listado_categorias():
    try:
        categorias = Categoria.select()
        if categorias:
            return list(categorias)
        return []
    except Exception as error:
        print(f'{mensaje_error}: {error}')
        return []

def obtener_categoria_id(id_categoria: int):
    try:
        return Categoria.get_or_none(Categoria.id_categoria == id_categoria)
    except Exception as error:
        print(f'{mensaje_error}: {error}')
        return None

def obtener_categoria_nombre(nombre_categoria: str):
    try:
        return Categoria.get_or_none(Categoria.nombre_categoria == nombre_categoria)
    except Exception as error:
        print(f'{mensaje_error}: {error}')
        return None

def guardar_categoria(categoria: Categoria):
    try:
        respuesta = categoria.save()
        if respuesta == 1:
            print(f'Se ha guardado con éxito: {categoria.nombre_categoria}')
            return categoria
    except Exception as error:
        print(f'{mensaje_error}: {error}')
        return None

def eliminar_categoria_bd(categoria: Categoria):
    try:
        nombre = categoria.nombre_categoria
        filas = categoria.delete_instance()
        if filas == 1:
            print(f'Categoría "{nombre}" eliminada con éxito.')
            return True
        return False
    except Exception as error:
        print(f'No se pudo eliminar (puede tener productos asociados): {error}')
        return False
