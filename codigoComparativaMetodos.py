import math

# ==========================================
# DEFINICIÓN DE LOS MÉTODOS NUMÉRICOS
# ==========================================

def biseccion(f, a, b, tol=1e-5, max_iter=100):
    """Retorna (raiz, iteraciones, tabla_de_datos)"""
    tabla = []
    iter_count = 0
    
    if f(a) * f(b) >= 0:
        return None, 0, [("Error: El intervalo no encierra una raíz (f(a) y f(b) tienen mismo signo).")]

    c = a
    while (b - a) / 2 > tol and iter_count < max_iter:
        iter_count += 1
        c = (a + b) / 2
        fc = f(c)
        tabla.append((iter_count, a, b, c, fc))
        
        if fc == 0:
            break
        elif f(a) * fc < 0:
            b = c
        else:
            a = c
            
    return c, iter_count, tabla

def newton_raphson(f, df, x0, tol=1e-5, max_iter=100):
    """Retorna (raiz, iteraciones, tabla_de_datos)"""
    tabla = []
    iter_count = 0
    x = x0
    error = tol + 1
    
    while error > tol and iter_count < max_iter:
        iter_count += 1
        fx = f(x)
        dfx = df(x)
        
        if dfx == 0:
            break # Evitar división por cero
            
        x_new = x - fx / dfx
        error = abs(x_new - x)
        tabla.append((iter_count, x, fx, dfx, error))
        x = x_new
        
    return x, iter_count, tabla

def secante(f, x0, x1, tol=1e-5, max_iter=100):
    """Retorna (raiz, iteraciones, tabla_de_datos)"""
    tabla = []
    iter_count = 0
    error = tol + 1
    
    while error > tol and iter_count < max_iter:
        iter_count += 1
        fx0 = f(x0)
        fx1 = f(x1)
        
        if fx1 - fx0 == 0:
            break # Evitar división por cero
            
        # Fórmula de la secante
        x_new = x1 - (fx1 * (x0 - x1)) / (fx0 - fx1)
        
        error = abs(x_new - x1)
        tabla.append((iter_count, x1, fx1, error))
        
        x0 = x1
        x1 = x_new
        
    return x1, iter_count, tabla

# ==========================================
# HERRAMIENTAS DE IMPRESIÓN Y ANÁLISIS
# ==========================================

def imprimir_tablas(titulo, res_bis, res_newton, res_secante):
    print("\n" + "="*80)
    print(f"EJERCICIO: {titulo}")
    print("="*80)

    # 1. BISECCIÓN
    root, iters, data = res_bis
    print(f"\n--- MÉTODO BISECCIÓN (Raíz: {root:.5f}, Iteraciones: {iters}) ---")
    print(f"{'Iter':<5} {'a':<10} {'b':<10} {'c (Raíz)':<10} {'f(c)':<10}")
    for row in data:
        if isinstance(row, str): print(row)
        else: print(f"{row[0]:<5} {row[1]:<10.4f} {row[2]:<10.4f} {row[3]:<10.4f} {row[4]:<10.6f}")

    # 2. NEWTON-RAPHSON
    root, iters, data = res_newton
    print(f"\n--- MÉTODO NEWTON-RAPHSON (Raíz: {root:.5f}, Iteraciones: {iters}) ---")
    print(f"{'Iter':<5} {'x_i':<10} {'f(x)':<10} {'f\'(x)':<10} {'Error':<10}")
    for row in data:
        print(f"{row[0]:<5} {row[1]:<10.4f} {row[2]:<10.4f} {row[3]:<10.4f} {row[4]:<10.6f}")

    # 3. SECANTE
    root, iters, data = res_secante
    print(f"\n--- MÉTODO SECANTE (Raíz: {root:.5f}, Iteraciones: {iters}) ---")
    print(f"{'Iter':<5} {'x_i':<10} {'f(x)':<10} {'Error':<10}")
    for row in data:
        print(f"{row[0]:<5} {row[1]:<10.4f} {row[2]:<10.4f} {row[3]:<10.6f}")

    # ANÁLISIS DE EFICIENCIA
    print("-" * 40)
    metodos = [("Bisección", res_bis[1]), ("Newton-Raphson", res_newton[1]), ("Secante", res_secante[1])]
    # Filtramos métodos que fallaron (0 iteraciones o None)
    metodos = [m for m in metodos if m[1] > 0]
    ganador = min(metodos, key=lambda x: x[1])
    
    print(f"🏆 ANÁLISIS DE EFICIENCIA:")
    print(f"El método más eficiente fue **{ganador[0].upper()}** con solo {ganador[1]} iteraciones.")
    print("-" * 40)


# ==========================================
# DEFINICIÓN DE LOS 4 EJERCICIOS
# ==========================================

# --- EJERCICIO 1 ---
# x^3 - e^(0.8x) = 20  -> f(x) = x^3 - e^(0.8x) - 20
def f1(x): return x**3 - math.exp(0.8*x) - 20
def df1(x): return 3*x**2 - 0.8*math.exp(0.8*x)

# --- EJERCICIO 2 ---
# 3sin(0.5x) - 0.5x + 2 = 0
def f2(x): return 3*math.sin(0.5*x) - 0.5*x + 2
def df2(x): return 1.5*math.cos(0.5*x) - 0.5

# --- EJERCICIO 3 ---
# x^3 - x^2*e^(-0.5x) - 3x = -1 -> f(x) = x^3 - x^2*e^(-0.5x) - 3x + 1
def f3(x): return x**3 - (x**2)*math.exp(-0.5*x) - 3*x + 1
def df3(x): 
    # Derivada usando regla del producto y cadena
    # Termino medio: d/dx (x^2 * e^-0.5x) = 2x*e^-0.5x + x^2*(-0.5)*e^-0.5x
    term_med = math.exp(-0.5*x) * (2*x - 0.5*x**2)
    return 3*x**2 - term_med - 3

# --- EJERCICIO 4 ---
# cos^2(x) - 0.5x*e^(0.3x) + 5 = 0
def f4(x): return (math.cos(x))**2 - 0.5*x*math.exp(0.3*x) + 5
def df4(x): 
    # Derivada cos^2(x) es 2cos(x)*(-sin(x)) = -sin(2x)
    # Derivada segundo termino regla producto
    term2 = 0.5 * math.exp(0.3*x) * (1 + 0.3*x)
    return -math.sin(2*x) - term2

# ==========================================
# EJECUCIÓN DEL PROGRAMA
# ==========================================

def main():
    tolerancia = 0.00001
    
    # EJERCICIO 1 (RAÍZ 1)
    res_b = biseccion(f1, 2, 4, tol=tolerancia)
    res_n = newton_raphson(f1, df1, 3, tol=tolerancia)
    res_s = secante(f1, 3, 4, tol=tolerancia)
    imprimir_tablas("1. Raíz aprox 3.2 (x^3 - e^0.8x = 20)", res_b, res_n, res_s)

    # EJERCICIO 1 (RAÍZ 2)
    res_b = biseccion(f1, 7, 8, tol=tolerancia)
    res_n = newton_raphson(f1, df1, 8, tol=tolerancia)
    res_s = secante(f1, 7, 8, tol=tolerancia)
    imprimir_tablas("1. Raíz aprox 7.49 (x^3 - e^0.8x = 20)", res_b, res_n, res_s)

    # EJERCICIO 2
    res_b = biseccion(f2, 5, 6, tol=tolerancia)
    res_n = newton_raphson(f2, df2, 5, tol=tolerancia)
    res_s = secante(f2, 5, 6, tol=tolerancia)
    imprimir_tablas("2. Solución Trigonométrica (3sin(0.5x)...)", res_b, res_n, res_s)

    # EJERCICIO 3 (RAÍZ 1 NEGATIVA)
    res_b = biseccion(f3, -2, -1, tol=tolerancia)
    res_n = newton_raphson(f3, df3, -1, tol=tolerancia)
    res_s = secante(f3, -2, -1, tol=tolerancia)
    imprimir_tablas("3. Raíz Negativa (x^3 - x^2e^-0.5x...)", res_b, res_n, res_s)

    # EJERCICIO 3 (RAÍZ 2 PEQUEÑA)
    res_b = biseccion(f3, 0, 1, tol=tolerancia)
    res_n = newton_raphson(f3, df3, 0, tol=tolerancia)
    res_s = secante(f3, 0, 1, tol=tolerancia)
    imprimir_tablas("3. Raíz Pequeña (x^3 - x^2e^-0.5x...)", res_b, res_n, res_s)
    
    # EJERCICIO 3 (RAÍZ 3 GRANDE)
    res_b = biseccion(f3, 1, 2, tol=tolerancia)
    res_n = newton_raphson(f3, df3, 2, tol=tolerancia)
    res_s = secante(f3, 1, 2, tol=tolerancia)
    imprimir_tablas("3. Raíz Grande (x^3 - x^2e^-0.5x...)", res_b, res_n, res_s)

    # EJERCICIO 4
    res_b = biseccion(f4, 3, 4, tol=tolerancia)
    res_n = newton_raphson(f4, df4, 4, tol=tolerancia)
    res_s = secante(f4, 3, 4, tol=tolerancia)
    imprimir_tablas("4. Raíz Positiva (cos^2x...)", res_b, res_n, res_s)

if __name__ == "__main__":
    main()