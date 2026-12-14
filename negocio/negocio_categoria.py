from prettytable import PrettyTable
from datos.modelos.categoria import Categoria
from datos.repositorio.repo_categoria import (
    listado_categorias,
    obtener_categoria_id,
    obtener_categoria_nombre,
    guardar_categoria,
    eliminar_categoria_bd
)
from auxiliares.datos_inventario import mensaje_error

def procesar_listado_categorias(tabla: PrettyTable):
    if tabla is not None:
        tabla.field_names = ['ID', 'Nombre Categoría']
        categorias = listado_categorias()
        if categorias:
            for c in categorias:
                tabla.add_row([c.id_categoria, c.nombre_categoria])
            return tabla
    return None

def categoria_por_id(id_categoria: int):
    return obtener_categoria_id(id_categoria)

def crear_objeto_categoria(nombre_categoria: str):
    try:
        if obtener_categoria_nombre(nombre_categoria.strip()):
            print('Ya existe una categoría con ese nombre.')
            return None
        categoria = Categoria()
        categoria.nombre_categoria = nombre_categoria.strip().title()
        return guardar_categoria(categoria)
    except Exception as error:
        print(f'{mensaje_error}: {error}')
        return None

def modificar_objeto_categoria(nuevo_nombre: str, categoria: Categoria):
    try:
        if nuevo_nombre:
            categoria.nombre_categoria = nuevo_nombre.strip().title()
        return guardar_categoria(categoria)
    except Exception as error:
        print(f'{mensaje_error}: {error}')
        return None

def eliminar_objeto_categoria(categoria: Categoria):
    return eliminar_categoria_bd(categoria)
