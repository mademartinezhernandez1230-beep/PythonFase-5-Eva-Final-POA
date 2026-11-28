#python3
""""
    Ejercicio #2 - Requisitos de desarrollo
      • Matriz:
      Crear una matriz con al menos 6 productos, pertenecientes a
      diferentes categorías.
      • Módulos:
      Implementar una función que calcule el precio final de un
      producto.
      Lógica de negocio:
      o Aplicar un 15% de descuento a los productos que:
      ▪ Pertenezcan a una categoría objetivo previamente
      definida, y
      ▪ Tengan un precio base mayor a un umbral
      establecido.
      Mantener el precio base si no se cumplen las condiciones.
      Salida:
        Mostrar el nombre del producto, su precio base y el precio final
        luego de aplicar la promoción (si corresponde).
    FUNDAMENTOS DE PROGRAMACIÓN - #213022
    Curso: #93
    Fase 5 - Evaluación Final POA
    Estudiante: Madelgy del Carmen Martinez Hernandez
    Tutor: EDER LEANDRO COSME
"""
DESCUENTO_POR_DEFECTO = 0.15
CATEGORIA_OBJETIVO_DEFECTO = "Platos Fuertes"
UMBRAL_PRECIO_DEFECTO = 20000.0
MIN_PRODUCTOS_RECOMENDADOS = 6


def inicializar_menu():
    """Crea la matriz inicial del menú con al menos 6 productos de distintas categorías."""
    return [
        ["Hamburguesa Clásica", "Platos Fuertes", 24000],
        ["Perro Caliente Especial", "Platos Fuertes", 18000],
        ["Limonada Natural", "Bebidas", 7000],
        ["Jugo de Frutos Rojos", "Bebidas", 16000],
        ["Torta de Chocolate", "Postres", 22000],
        ["Helado de Vainilla", "Postres", 9000],
    ]


def validar_producto(producto):
    """Verifica que el producto tenga la estructura [nombre, categoria, precio_base]."""
    if not isinstance(producto, (list, tuple)) or len(producto) != 3:
        return 0
    nombre, categoria, precio_base = producto
    if not isinstance(nombre, str) or not nombre.strip():
        return 0
    if not isinstance(categoria, str) or not categoria.strip():
        return 0
    if not isinstance(precio_base, (int, float)) or precio_base < 0:
        return 0
    return 1


def agregar_producto_a_menu(menu, nombre, categoria, precio_base):
    """Agrega un producto válido a la matriz del menú y retorna 1 si tuvo éxito o 0 si no."""
    nuevo_producto = [nombre.strip(), categoria.strip(), float(precio_base)]
    if validar_producto(nuevo_producto) == 0:
        return 0
    menu.append(nuevo_producto)
    return 1


def calcular_precio_final(
    producto,
    categoria_objetivo=CATEGORIA_OBJETIVO_DEFECTO,
    umbral=UMBRAL_PRECIO_DEFECTO,
    descuento=DESCUENTO_POR_DEFECTO,
):
    """
    Calcula el precio final de un producto:
    - Si pertenece a la categoría objetivo y su precio base es mayor al umbral,
      aplica el descuento indicado.
    - Si no cumple ambas condiciones, mantiene el precio base.
    """
    if validar_producto(producto) == 0:
        return 0.0

    _, categoria, precio_base = producto
    cat_prod = categoria.strip().lower()
    cat_obj = categoria_objetivo.strip().lower()

    if cat_prod == cat_obj and precio_base > umbral:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base

    return round(float(precio_final), 2)


def mostrar_menu_promocion(
    menu,
    categoria_objetivo=CATEGORIA_OBJETIVO_DEFECTO,
    umbral=UMBRAL_PRECIO_DEFECTO,
    descuento=DESCUENTO_POR_DEFECTO,
):
    """Muestra el nombre, precio base y precio final de cada producto del menú."""
    if not menu:
        print("\nEl menú está vacío. Registre productos primero.")
        return

    porcentaje_txt = f"{descuento * 100:.1f}".rstrip("0").rstrip(".")
    print(
        f"\n--- Menú con Promoción ({porcentaje_txt}% en '{categoria_objetivo}' "
        f"con precio base mayor a ${umbral:,.0f}) ---"
    )
    print(f"{'Producto':<25} | {'Categoría':<15} | {'Base':>10} | {'Final':>10} | {'Promo'}")
    print("-" * 78)

    for producto in menu:
        if validar_producto(producto) == 0:
            print("Producto inválido encontrado en la matriz.")
            continue

        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(producto, categoria_objetivo, umbral, descuento)
        aplico_promo = f"Sí (-{porcentaje_txt}%)" if precio_final < precio_base else "No"

        print(
            f"{nombre:<25} | {categoria:<15} | ${precio_base:>9,.0f} | "
            f"${precio_final:>9,.0f} | {aplico_promo}"
        )


def registrar_menu_interactivo(menu_actual):
    """Permite agregar productos al menú actual o reemplazarlo por un menú nuevo."""
    print("\n--- REGISTRAR MENÚ ---")
    print("1. Agregar nuevos productos al menú actual.")
    print("2. Reemplazar todo el menú por uno nuevo.")
    print("3. Volver al menú principal.")

    sub_op = input("Seleccione una opción (1-3): ").strip()
    if sub_op == "3":
        return menu_actual

    if sub_op == "2":
        menu_trabajo = []
    elif sub_op == "1":
        menu_trabajo = list(menu_actual)
    else:
        print("Opción no válida.")
        return menu_actual

    while True:
        nombre = input("\nNombre del producto (o escriba 'fin' para terminar): ").strip()
        if nombre.lower() == "fin":
            break

        categoria = input("Categoría del producto: ").strip()
        try:
            precio_base = float(input("Precio base del producto: "))
        except ValueError:
            print("Precio no válido. Ingrese un número.")
            continue

        if agregar_producto_a_menu(menu_trabajo, nombre, categoria, precio_base) == 1:
            print(f"Producto '{nombre}' registrado correctamente.")
        else:
            print("Datos inválidos. Verifique nombre, categoría y que el precio sea >= 0.")

    if len(menu_trabajo) < MIN_PRODUCTOS_RECOMENDADOS:
        print(
            f"Aviso: El menú tiene {len(menu_trabajo)} producto(s). "
            f"El requisito pide al menos {MIN_PRODUCTOS_RECOMENDADOS} productos."
        )

    return menu_trabajo


def menu_principal():
    menu = inicializar_menu()
    categoria_actual = CATEGORIA_OBJETIVO_DEFECTO
    umbral_actual = UMBRAL_PRECIO_DEFECTO
    descuento_actual = DESCUENTO_POR_DEFECTO
    opcion = 0

    while opcion != 5:
        porcentaje_actual = descuento_actual * 100
        print("\n==============================================")
        print("Menú Principal: Restaurante Fase 5 - Evaluación Final POA")
        print(
            f"Configuración actual -> Categoría: '{categoria_actual}' | "
            f"Umbral: ${umbral_actual:,.0f} | Descuento: {porcentaje_actual:.1f}%"
        )
        print("==============================================")
        print("1. Ver Menú y Precios con Promoción.")
        print("2. Registrar Menú.")
        print("3. Registrar % de Descuento.")
        print("4. Registrar Umbral y Categoría Objetivo.")
        print("5. Salir.")

        try:
            opcion = int(input("¿Cuál es su opción? "))
        except ValueError:
            print("Opción no válida. Ingrese un número del 1 al 5.")
            continue

        if opcion == 1:
            mostrar_menu_promocion(menu, categoria_actual, umbral_actual, descuento_actual)

        elif opcion == 2:
            menu = registrar_menu_interactivo(menu)

        elif opcion == 3:
            print("\n--- REGISTRAR % DE DESCUENTO ---")
            try:
                nuevo_porcentaje = float(input("Ingrese el porcentaje de descuento (ej. 15 para 15%): "))
                if 0 <= nuevo_porcentaje <= 100:
                    descuento_actual = nuevo_porcentaje / 100.0
                    print(f"Porcentaje de descuento actualizado a {nuevo_porcentaje:.1f}%.")
                else:
                    print("El porcentaje debe estar entre 0 y 100.")
            except ValueError:
                print("Ingrese un número válido.")

        elif opcion == 4:
            print("\n--- REGISTRAR UMBRAL Y CATEGORÍA OBJETIVO ---")
            nueva_cat = input("Ingrese la categoría objetivo: ").strip()
            if not nueva_cat:
                print("La categoría no puede estar vacía.")
                continue

            try:
                nuevo_umbral = float(input("Ingrese el umbral de precio base: "))
                if nuevo_umbral < 0:
                    print("El umbral no puede ser negativo.")
                    continue
            except ValueError:
                print("Ingrese un número válido para el umbral.")
                continue

            categoria_actual = nueva_cat
            umbral_actual = nuevo_umbral
            print(
                f"Configuración guardada -> Categoría: '{categoria_actual}' | "
                f"Umbral de precio base: ${umbral_actual:,.0f}."
            )

        elif opcion == 5:
            print("\n¡Gracias por usar el script para la actividad Fase 5 - Evaluación Final POA! Madelgy Martinez")

        else:
            print("Opción no reconocida. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()
