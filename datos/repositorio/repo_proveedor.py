from datos.modelos.proveedor import Proveedor
from auxiliares.datos_inventario import mensaje_error

def listado_proveedores():
    try:
        proveedores = Proveedor.select()
        if proveedores:
            return list(proveedores)
        return []
    except Exception as error:
        print(f'{mensaje_error}: {error}')
        return []

def obtener_proveedor_id(id_proveedor: int):
    try:
        return Proveedor.get_or_none(Proveedor.id_proveedor == id_proveedor)
    except Exception as error:
        print(f'{mensaje_error}: {error}')
        return None

def obtener_proveedor_nombre(nombre_proveedor: str):
    try:
        return Proveedor.get_or_none(Proveedor.nombre == nombre_proveedor)
    except Exception as error:
        print(f'{mensaje_error}: {error}')
        return None

def guardar_proveedor(proveedor: Proveedor):
    try:
        respuesta = proveedor.save()
        if respuesta == 1:
            print(f'Se ha guardado con éxito: {proveedor.nombre}')
            return proveedor
    except Exception as error:
        print(f'{mensaje_error}: {error}')
        return None

def eliminar_proveedor_bd(proveedor: Proveedor):
    try:
        nombre = proveedor.nombre
        filas = proveedor.delete_instance()
        if filas == 1:
            print(f'Proveedor "{nombre}" eliminado con éxito.')
            return True
        return False
    except Exception as error:
        print(f'No se pudo eliminar (puede tener productos asociados): {error}')
        return False
