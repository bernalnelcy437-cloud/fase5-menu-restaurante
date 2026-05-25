# =============================================================================
# PROGRAMA: Gestión de Promociones - Menú de Restaurante
# CURSO: Fundamentos de Programación (Fase 5 - Evaluación Final POA)
# ENFOQUE: Estructurado y Modular
# =============================================================================

def calcular_precio_final(categoria_producto, precio_base, categoria_objetivo, umbral_precio):
    """
    Módulo (Función) para calcular el precio final aplicando la lógica de negocio:
    - 15% de descuento si coincide la categoría y el precio supera el umbral.
    - Mantiene el precio base en caso contrario.
    """
    # 15% de descuento significa pagar el 85% del valor base
    DESCUENTO = 0.15 
    
    if categoria_producto.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        precio_final = precio_base * (1 - DESCUENTO)
    else:
        precio_final = precio_base
        
    return precio_final


def ejecutar_sistema_gestion():
    # 1. DEFINICIÓN DE LA MATRIZ (Mínimo 6 productos con datos reales)
    # Estructura: [Nombre del Producto, Categoría, Precio Base]
    menu_restaurante = [
        ["Hamburguesa Angus", "Plato Fuerte", 32000],
        ["Lasagna Boloñesa",  "Plato Fuerte", 28000],
        ["Limonada Cerezada", "Bebidas",       9500],
        ["Cerveza Artesanal", "Bebidas",      14000],
        ["Volcán de Chocolate","Postres",      16000],
        ["Cheesecake Frutos", "Postres",      15000]
    ]
    
    print("====================================================")
    print("   SISTEMA DE GESTIÓN DE PROMOCIONES - RESTAURANTE")
    print("====================================================\n")
    
    # 2. ENTRADA DE DATOS PARA LA LOGICA DE NEGOCIO
    print("--- Configuración de la Promoción Actual ---")
    print("Categorías disponibles: Plato Fuerte, Bebidas, Postres")
    categoria_objetivo = input("Ingrese la categoría a aplicar promoción: ").strip()
    
    try:
        umbral_precio = float(input("Ingrese el umbral de precio mínimo (ej. 15000): "))
    except ValueError:
        print("\n[Error] El umbral debe ser un número válido. Se asignará 0 por defecto.")
        umbral_precio = 0.0

    print("\n====================================================")
    print("               REPORTE DE PRECIOS FINALES           ")
    print("====================================================")
    print(f"Promoción: 15% desc. en '{categoria_objetivo}' con precio > ${umbral_precio:,.0f}")
    print("----------------------------------------------------")
    print(f"{'Producto':<22} | {'Categoría':<12} | {'P. Base':<8} | {'P. Final':<8}")
    print("----------------------------------------------------")
    
    # 3. PROCESAMIENTO Y SALIDA (Estructuras Repetitivas y Matrices)
    for producto in menu_restaurante:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]
        
        # Llamado al módulo/función de cálculo
        precio_final = calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio)
        
        # Formatear la salida en columnas alineadas
        print(f"{nombre:<22} | {categoria:<12} | ${precio_base:<7,.0f} | ${precio_final:<7,.0f}")
        
    print("====================================================")

# Ejecución del programa principal
if __name__ == "__main__":
    ejecutar_sistema_gestion()