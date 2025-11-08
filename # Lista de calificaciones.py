# Lista de calificaciones
calificaciones = [8, 2, 9, 8, 7, 10, 4, 7, 3, 2, 8, 9]

# Inicializar contadores
aprobados = 0
no_aprobados = 0

# Recorrer la lista y contar
for nota in calificaciones:
    if nota >= 7: 
        aprobados += 1
    else:
        no_aprobados += 1

# Mostrar resultados
print(f'Estudiantes aprobados: {aprobados}' )
print(f'Estudiantes no aprobados: {no_aprobados}' )
    