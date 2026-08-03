import numpy as np

class DualSimplex:
    def __init__(self, c, A, b):
        """
        Inicializa el solver del Método Simplex Dual.
        Problema estándar (Minimización):
        Minimizar Z = c^T x
        Sujeto a: Ax <= b
                  x >= 0
        """
        self.c = np.array(c, dtype=float)
        self.A = np.array(A, dtype=float)
        self.b = np.array(b, dtype=float)
        
        self.num_vars = len(self.c)
        self.num_constraints = len(self.b)
        
        # Construir el tableau inicial
        # Columnas: x1 ... xn, s1 ... sm, RHS
        self.tableau = np.zeros((self.num_constraints + 1, self.num_vars + self.num_constraints + 1))
        
        # Fila objetivo (Fila 0)
        self.tableau[0, :self.num_vars] = self.c
        
        # Filas de restricciones (Filas 1 a m)
        self.tableau[1:, :self.num_vars] = self.A
        self.tableau[1:, self.num_vars:-1] = np.eye(self.num_constraints)
        self.tableau[1:, -1] = self.b
        
        # Las variables básicas iniciales son las de holgura (slacks)
        self.basic_vars = list(range(self.num_vars, self.num_vars + self.num_constraints))
        self.iteration = 0

    def print_dictionary(self):
        print(f"\n{'-'*15} Iteración {self.iteration} {'-'*15}")
        
        # Valor objetivo
        obj_val = -self.tableau[0, -1] # Z = -tableau[0, -1]
        
        # Términos de la función objetivo
        obj_terms = []
        for j in range(self.num_vars + self.num_constraints):
            if j not in self.basic_vars:
                coef = self.tableau[0, j]
                if abs(coef) > 1e-9:
                    obj_terms.append(f"{coef:+.4g}*x{j+1}")
        
        obj_str = " ".join(obj_terms) if obj_terms else "0"
        print(f"Z = {obj_val:.4g} {'+' if obj_str and not obj_str.startswith('-') and not obj_str.startswith('+') else ''} {obj_str}")
        
        # Restricciones (Diccionario)
        for i in range(self.num_constraints):
            b_var = self.basic_vars[i]
            rhs = self.tableau[i+1, -1]
            terms = []
            for j in range(self.num_vars + self.num_constraints):
                if j not in self.basic_vars:
                    coef = -self.tableau[i+1, j]
                    if abs(coef) > 1e-9:
                        terms.append(f"{coef:+.4g}*x{j+1}")
            terms_str = " ".join(terms) if terms else "0"
            print(f"x{b_var+1} = {rhs:.4g} {'+' if terms_str and not terms_str.startswith('-') and not terms_str.startswith('+') else ''} {terms_str}")
        print("-" * 43)
            
    def solve(self):
        self.print_dictionary()
        
        while True:
            # 1. Condición de factibilidad: ¿Todos los b_i >= 0?
            b_col = self.tableau[1:, -1]
            if np.all(b_col >= -1e-9):
                print("\n*** ¡Solución óptima y factible encontrada! ***")
                return self.get_solution()
                
            # 2. Selección de la variable que sale
            # Buscar el b_i más negativo
            leaving_row_idx = np.argmin(b_col) + 1 # +1 por la fila objetivo
            leaving_var = self.basic_vars[leaving_row_idx - 1]
            
            # 3. Condición de infactibilidad
            # Revisar la fila de la variable que sale en el tableau
            row = self.tableau[leaving_row_idx, :-1]
            if np.all(row >= -1e-9):
                print(f"\n*** ¡El problema es INFACTIBLE! ***")
                print(f"La fila correspondiente a la variable de salida (x{leaving_var+1}) no tiene coeficientes negativos en el tableau.")
                return None
                
            # 4. Selección de la variable que entra (Prueba del cociente)
            obj_row = self.tableau[0, :-1]
            ratios = np.full(len(obj_row), np.inf)
            
            for j in range(len(obj_row)):
                if row[j] < -1e-9:
                    ratios[j] = abs(obj_row[j] / row[j])
                    
            entering_col_idx = np.argmin(ratios)
            entering_var = entering_col_idx
            
            print(f"\n-> Variable que SALE:  x{leaving_var+1} (RHS = {self.tableau[leaving_row_idx, -1]:.4g})")
            print(f"-> Variable que ENTRA: x{entering_var+1}")
            
            # 5. Pivoteo
            self.pivot(leaving_row_idx, entering_col_idx)
            self.basic_vars[leaving_row_idx - 1] = entering_var
            self.iteration += 1
            
            self.print_dictionary()

    def pivot(self, row_idx, col_idx):
        pivot_element = self.tableau[row_idx, col_idx]
        self.tableau[row_idx, :] /= pivot_element
        
        for i in range(self.tableau.shape[0]):
            if i != row_idx:
                multiplier = self.tableau[i, col_idx]
                self.tableau[i, :] -= multiplier * self.tableau[row_idx, :]

    def get_solution(self):
        sol = np.zeros(self.num_vars + self.num_constraints)
        for i, var in enumerate(self.basic_vars):
            sol[var] = self.tableau[i+1, -1]
            
        obj_val = -self.tableau[0, -1]
        
        print("\n=== Solución Óptima ===")
        for j in range(self.num_vars):
            print(f"x{j+1} = {sol[j]:.4g}")
        for j in range(self.num_vars, self.num_vars + self.num_constraints):
            print(f"s{j-self.num_vars+1} (x{j+1}) = {sol[j]:.4g}")
        print(f"Valor óptimo de Z = {obj_val:.4g}")
        print("=======================\n")
        return sol, obj_val
