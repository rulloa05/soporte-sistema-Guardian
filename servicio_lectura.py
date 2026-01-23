import pandas as pd
import os

# Nombre del archivo
ARCHIVO = "productos.xlsx"

def menu():
    """Muestra el menú principal"""
    print("\n=== SERVICIO DE LECTURA DE DOCUMENTOS ===")
    print("1. Agregar producto")
    print("2. Leer archivo")
    print("3. Mostrar todos los productos")
    print("4. Validar si existe el archivo")
    print("5. Salir")
    return input("Seleccione una opción: ")

def agregar_producto():
    """Permite ingresar datos por teclado"""
    print("\n--- Agregar Producto ---")
    codigo = input("Código del producto: ")
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad: "))
    
    # Crear DataFrame con el nuevo producto
    nuevo_producto = pd.DataFrame({
        'Codigo': [codigo],
        'Nombre': [nombre],
        'Precio': [precio],
        'Cantidad': [cantidad]
    })
    
    # Si el archivo existe, agregar al final
    if os.path.exists(ARCHIVO):
        df_existente = pd.read_excel(ARCHIVO)
        df_actualizado = pd.concat([df_existente, nuevo_producto], ignore_index=True)
        df_actualizado.to_excel(ARCHIVO, index=False)
    else:
        # Si no existe, crear nuevo archivo
        nuevo_producto.to_excel(ARCHIVO, index=False)
    
    print("✓ Producto agregado exitosamente")

def leer_archivo():
    """Lee y muestra el contenido del archivo"""
    if not os.path.exists(ARCHIVO):
        print("✗ El archivo no existe")
        return
    
    try:
        df = pd.read_excel(ARCHIVO)
        print("\n--- Contenido del Archivo ---")
        print(df.to_string(index=False))
    except Exception as e:
        print(f"✗ Error al leer el archivo: {e}")

def mostrar_todos():
    """Muestra toda la información del archivo"""
    if not os.path.exists(ARCHIVO):
        print("✗ No hay datos para mostrar. El archivo no existe.")
        return
    
    try:
        df = pd.read_excel(ARCHIVO)
        print("\n=== TODOS LOS PRODUCTOS ===")
        print(f"Total de productos: {len(df)}")
        print(df.to_string(index=False))
        print(f"\nValor total inventario: ${df['Precio'].sum():.2f}")
    except Exception as e:
        print(f"✗ Error: {e}")

def validar_archivo():
    """Valida si el archivo existe o no"""
    if os.path.exists(ARCHIVO):
        print(f"✓ El archivo '{ARCHIVO}' EXISTE")
        tamaño = os.path.getsize(ARCHIVO)
        print(f"  Tamaño: {tamaño} bytes")
    else:
        print(f"✗ El archivo '{ARCHIVO}' NO EXISTE")

def main():
    """Función principal"""
    while True:
        opcion = menu()
        
        if opcion == '1':
            agregar_producto()
        elif opcion == '2':
            leer_archivo()
        elif opcion == '3':
            mostrar_todos()
        elif opcion == '4':
            validar_archivo()
        elif opcion == '5':
            print("¡Hasta luego!")
            break
        else:
            print("✗ Opción inválida")

if __name__ == "__main__":
    main()
