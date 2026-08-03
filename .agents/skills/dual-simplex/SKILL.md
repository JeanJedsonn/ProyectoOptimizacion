---
name: dual-simplex
description: Guía y directrices para formular problemas de optimización lineal, ejecutar y extender el algoritmo Simplex Dual implementado en este repositorio.
---

# Dual Simplex Solver Skill

Este skill proporciona la información técnica, convenciones y procedimientos necesarios para trabajar con el solver de Programación Lineal basado en el **Método Simplex Dual** de este proyecto.

---

## 1. Estructura del Proyecto

- `dual_simplex.py`: Implementación de la clase `DualSimplex`, manejo del tableau, pivoteo de Gauss-Jordan, prueba de cocientes (ratio test) y visualización de diccionarios por iteración.
- `main.py`: Punto de entrada interactivo y CLI para cargar problemas desde archivos o ejecutar el caso por defecto.
- `problem.txt`: Archivo de ejemplo con problema factible y solución óptima.
- `infeasible.txt`: Archivo de ejemplo para validación de condición de infactibilidad.

---

## 2. Formulación Estándar del Problema

El solver asume problemas de **Minimización** en forma estándar Simplex Dual:

$$
\begin{aligned}
\text{Minimizar } & Z = c^T x \\
\text{Sujeto a: } & A x \le b \\
& x \ge 0
\end{aligned}
$$

### Requisitos iniciales para Simplex Dual:
1. **Factibilidad Dual (Optimalidad de Costos):** $c_j \ge 0$ para todas las variables de decisión.
2. **Infactibilidad Primal Inicial:** Al menos un $b_i < 0$ en el vector RHS (las variables de holgura iniciales son negativas).

### Reglas de Transformación:
- **Restricciones $\ge$ a $\le$:** Multiplicar toda la fila de la desigualdad por $-1$.
  Ejemplo: $x_1 + 2x_2 \ge 3 \implies -x_1 - 2x_2 \le -3$.
- **Maximización a Minimización:** $\max Z \iff \min (-Z)$. Asegurar que los costos relativos cumplan la condición de optimalidad dual inicial.

---

## 3. Formato de Archivo de Problema (`.txt`)

Los archivos de entrada son evaluados usando sintaxis de listas de Python:

```python
c = [c1, c2, ..., cn]
A = [[a11, a12, ..., a1n], [a21, a22, ..., a2n], ..., [am1, am2, ..., amn]]
b = [b1, b2, ..., bm]
```

### Ejemplo (`problem.txt`):
```python
c = [2, 3, 4]
A = [[-1, -2, -1], [-2, 1, -3]]
b = [-3, -4]
```

---

## 4. Ejecución y Uso

### Entorno Virtual
Asegurarse de tener el entorno virtual activo con `numpy` instalado:
```powershell
.\.venv\Scripts\Activate.ps1
```

### Ejecutar Ejemplo por Defecto
```powershell
python main.py
```

### Ejecutar Archivo Específico
```powershell
python main.py problem.txt
python main.py infeasible.txt
```

---

## 5. Lógica del Algoritmo Simplex Dual

1. **Condición de Factibilidad Primal:**
   - Si $\forall i, b_i \ge 0$, el tableau actual es factible y óptimo. Terminar.
2. **Variable que Sale (Fila Pivote $r$):**
   - Se escoge la fila con el valor más negativo en el vector $b$:
     $$r = \arg\min_i (b_i)$$
3. **Prueba de Infactibilidad:**
   - Si en la fila $r$ todos los coeficientes $a_{rj} \ge 0$, el problema es **infactible**.
4. **Variable que Entra (Columna Pivote $s$ - Regla del Cociente):**
   - Para todos los $j$ donde $a_{rj} < 0$:
     $$s = \arg\min_{j : a_{rj} < 0} \left| \frac{c_j}{a_{rj}} \right|$$
5. **Pivoteo:**
   - Realizar eliminación de Gauss-Jordan sobre el elemento pivote $a_{rs}$ y actualizar el vector de variables básicas.
6. **Iterar** hasta alcanzar optimalidad o detectar infactibilidad.

---

## 6. Buenas Prácticas y Directrices de Desarrollo

- **Tolerancias Numéricas:** Usar comparaciones con tolerancia $\epsilon \approx 10^{-9}$ (`-1e-9`) para evitar errores de precisión en punto flotante (`np.all(b_col >= -1e-9)`).
- **Consistencia de Índices:** Recordar que internamente las variables de decisión van de $0$ a $n-1$ ($x_1 \dots x_n$) y las holguras de $n$ a $n+m-1$ ($s_1 \dots s_m$).
- **Impresión de Diccionarios:** Mantener el formato legible en `print_dictionary()` mostrando los términos no nulos de $Z$ y las restricciones.
