from prettytable import PrettyTable
from datos.modelos.proveedor import Proveedor
from datos.repositorio.repo_proveedor import (
    listado_proveedores,
    obtener_proveedor_id,
    obtener_proveedor_nombre,
    guardar_proveedor,
    eliminar_proveedor_bd
)
from auxiliares.datos_inventario import mensaje_error

def procesar_listado_proveedores(tabla: PrettyTable):
    if tabla is not None:
        tabla.field_names = ['ID', 'Nombre', 'Teléfono', 'Correo']
        proveedores = listado_proveedores()
        if proveedores:
            for p in proveedores:
                tabla.add_row([
                    p.id_proveedor,
                    p.nombre,
                    p.telefono if p.telefono else 'Sin teléfono',
                    p.email if p.email else 'Sin correo'
                ])
            return tabla
    return None

def proveedor_por_id(id_proveedor: int):
    return obtener_proveedor_id(id_proveedor)

def crear_objeto_proveedor(nombre: str, telefono: str, email: str):
    try:
        if obtener_proveedor_nombre(nombre.strip()):
            print('Ya existe un proveedor con ese nombre.')
            return None
        proveedor = Proveedor()
        proveedor.nombre = nombre.strip().title()
        proveedor.telefono = telefono.strip() if telefono else None
        proveedor.email = email.strip().lower() if email else None
        return guardar_proveedor(proveedor)
    except Exception as error:
        print(f'{mensaje_error}: {error}')
        return None

def modificar_objeto_proveedor(nuevo_nombre: str, nuevo_tel: str, nuevo_email: str, proveedor: Proveedor):
    try:
        if nuevo_nombre:
            proveedor.nombre = nuevo_nombre.strip().title()
        if nuevo_tel:
            proveedor.telefono = nuevo_tel.strip()
        if nuevo_email:
            proveedor.email = nuevo_email.strip().lower()
        return guardar_proveedor(proveedor)
    except Exception as error:
        print(f'{mensaje_error}: {error}')
        return None

def eliminar_objeto_proveedor(proveedor: Proveedor):
    return eliminar_proveedor_bd(proveedor)
