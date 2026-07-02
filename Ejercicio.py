def min_path_sum(costo):
    filas = len(costo)
    columnas = len(costo[0])
    
    dp = [[0 for _ in range(columnas)] for _ in range(filas)]
    
    
    dp[0][0] = costo[0][0]
    
    for c in range(1, columnas):
        dp[0][c] = costo[0][c] + dp[0][c-1]
        
    for f in range(1, filas):
        dp[f][0] = costo[f][0] + dp[f-1][0]
        
    for f in range(1, filas):
        for c in range(1, columnas):
            dp[f][c] = costo[f][c] + min(dp[f-1][c], dp[f][c-1])
            
    return dp[filas-1][columnas-1], dp


matriz_costo = [
    [9, 6, 4],
    [8, 3, 5],
    [2, 1, 7]
]

resultado, matriz_dp = min_path_sum(matriz_costo)

print(f"El valor del camino más corto es: {resultado}")
print("\nMatriz de Camino acumulado calculada:")
for fila in matriz_dp:
    print(fila)