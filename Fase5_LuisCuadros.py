#Nombre del estudiante: Luis Alfredo Cuadros Yepes
#Grupo:2013022B_2201
#Programa:Ingeniería Electrónica
#Código Fuente: autoría propia


#Matriz de productos
#[Nombre del producto, Categoría, Precio Base]


inventario=[
    ["Martillo","Herramientas", 54900],
    ["Alicate Punta Larga", "Herramientas", 35900],
    ["Cemento Gris 50 Kg","Material", 32600],
    ["Serrucho profesional","Herramientas",41900],
    ["Caneca Pintura tipo 1","Material",401900],
    ["Destornillador de estrella","Herramientas",20900]
    ]

categoria_Objetivo="Material"
precio_Base=50000
porDesc=0.15

print("=============================================")
print("-----------CALCULO DE DESCUENTOS-------------")
print(f"Categoria Objetivo: {categoria_Objetivo}")
print(f"Precio de comparacion: {precio_Base}")
print(f"Descuento: {porDesc*100}%")
print("=============================================\n")


for producto in inventario:
    
    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]
    
    if categoria == categoria_Objetivo and precio > precio_Base:
        descuento = precio*porDesc
        precio_final=precio*(1-porDesc)
    else:
        descuento=0
        precio_final=precio
        
    print(f"Producto: {nombre}" )
    print(f"Categoría: {categoria}")
    print(f"Precio Original: ${precio}")
    print(f"Descuento: ${descuento}")
    print(f"Precio Final: ${precio_final}")
    print("---------------------------------")

    