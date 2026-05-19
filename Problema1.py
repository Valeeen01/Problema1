def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


sesiones = [
    ["C001", 200, 10],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 300, 12],
    ["C005", 80, 1]
]

print("INFORME DE COMPROMISO\n")

for cliente in sesiones:
    print(cliente[0], "→", clasificar_compromiso(cliente[1], cliente[2]))