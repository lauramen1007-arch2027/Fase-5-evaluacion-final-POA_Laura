# Matriz de datos de clientes_De_Laura sofia Mendez Lugo* 2027
clientes = [
    ["C001", 250, 12],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 300, 15],
    ["C005", 50, 7]
]

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"

# Informe final
print("INFORME DE COMPROMISO DE CLIENTES")
print("----------------------------------")

for cliente in clientes:

    id_cliente = cliente[0]
    duracion = cliente[1]
    clics = cliente[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente)
    print("Clasificación:", clasificacion)
    print("----------------------------------")