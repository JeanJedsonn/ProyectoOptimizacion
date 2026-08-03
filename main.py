import sys
import ast
import numpy as np
from dual_simplex import DualSimplex

def load_problem_from_file(filename):
    """
    Lee un problema de programación lineal desde un archivo de texto.
    Formato esperado:
    c = [c1, c2, ..., cn]
    A = [[a11, a12, ..., a1n], ..., [am1, am2, ..., amn]]
    b = [b1, ..., bm]
    """
    try:
        with open(filename, 'r') as f:
            lines = f.readlines()
            
        c = ast.literal_eval(lines[0].split('=')[1].strip())
        A = ast.literal_eval(lines[1].split('=')[1].strip())
        b = ast.literal_eval(lines[2].split('=')[1].strip())
        
        return c, A, b
    except Exception as e:
        print(f"Error al leer el archivo: {e}")
        return None, None, None

def main():
    if len(sys.argv) > 1:
        filename = sys.argv[1]
        print(f"Cargando problema desde {filename}...")
        c, A, b = load_problem_from_file(filename)
        if c is None:
            return
    else:
        print("Usando problema de ejemplo por defecto (Minimización)...")
        # Ejemplo: Minimizar Z = 2x1 + 3x2 + 4x3
        # Sujeto a: 
        #  x1 + 2x2 + x3 >= 3   =>  -x1 - 2x2 - x3 <= -3
        # 2x1 - x2 + 3x3 >= 4   => -2x1 + x2 - 3x3 <= -4
        # x1, x2, x3 >= 0
        c = [2, 3, 4]
        A = [
            [-1, -2, -1],
            [-2,  1, -3]
        ]
        b = [-3, -4]

    solver = DualSimplex(c, A, b)
    solver.solve()

if __name__ == "__main__":
    main()
