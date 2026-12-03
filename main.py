from pysat.solvers import Glucose4

formula = Glucose4()

# CRIANDO OS SIMBOLOS PROPOSICIONAIS
mapping_to_int = {}  # MAPEIA CADA SIMBOLO NO SUDOKU PARA UM INTEIRO
mapping_from_int = {}  # MAPEIA DE VOLTA INT -> SIMBOLO
counter_mapping = 1

# nomenclatura das variáveis:
# quadrante: os 9 quadrados mais externos do sudoku
# matrix: posição dos 9 quadrados internos de um quadrante
# value: valor da posicao de um quadrado interno. Vai de 1 até 9

# exemplo: 7_1_2_3_2
# significa que o numero 7 está na posicao 1,2 do quadrante 3,2

for quadrant_i in [1, 2, 3]:
    for quadrant_j in [1, 2, 3]:
        for matrix_i in [1, 2, 3]:
            for matrix_j in [1, 2, 3]:
                for value in range(1, 10):
                    proposition = (
                        f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"
                    )
                    mapping_to_int[proposition] = counter_mapping
                    mapping_from_int[counter_mapping] = proposition
                    counter_mapping += 1

# GARANTE QUE SE CADA QUADRADINHO TIVER UM NUMERO, ELE É O UNICO
# EXEMPLO: NÃO COEXISTEM 7_1_2_3_2 e 5_1_2_3_2
for quadrant_i in [1, 2, 3]:
    for quadrant_j in [1, 2, 3]:
        for matrix_i in [1, 2, 3]:
            for matrix_j in [1, 2, 3]:
                for value in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
                    for different_value in [u for u in range(1, 10) if u != value]:
                        literal_1 = mapping_to_int[
                            f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"
                        ]
                        literal_2 = mapping_to_int[
                            f"{different_value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"
                        ]
                        formula.add_clause([-literal_1, -literal_2])

# # teste 1: 2 valores diferentes no mesmo quadradinho :

# formula.add_clause([mapping_to_int[f"{1}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{2}_{1}_{1}_{1}_{1}"]])
# print("(Teste 1)")
# print(formula.solve())
# print(formula.get_model())

# -> Fail

# # teste 2: caso aceitável:

# formula.add_clause([mapping_to_int[f"{1}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{2}_{1}_{2}_{1}_{1}"]])
# print("(Teste 2)")
# print(formula.solve())
# print(formula.get_model())

# -> Devolve Solve


# GARANTIR QUE CADA QUADRADINHO TEM PELO MENOS UM NUMERO DE 1 A 9
for quadrant_i in [1, 2, 3]:
    for quadrant_j in [1, 2, 3]:
        for matrix_i in [1, 2, 3]:
            for matrix_j in [1, 2, 3]:
                clause = []
                for value in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
                    proposition = mapping_to_int[
                        f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"
                    ]
                    clause.append(proposition)
                formula.add_clause(clause)

# # teste 3: Um quadradinho com nenhum valor:

# formula.add_clause([-mapping_to_int[f"{1}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([-mapping_to_int[f"{2}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([-mapping_to_int[f"{3}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([-mapping_to_int[f"{4}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([-mapping_to_int[f"{5}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([-mapping_to_int[f"{6}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([-mapping_to_int[f"{7}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([-mapping_to_int[f"{8}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([-mapping_to_int[f"{9}_{1}_{1}_{1}_{1}"]])
# print("(Teste 3)")
# print(formula.solve())
# print(formula.get_model())

# -> Fail

# NÃO REPETIÇÃO DENTRO DE UM QUADRANTE
for quadrant_i in [1, 2, 3]:
    for quadrant_j in [1, 2, 3]:
        for value in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
            clause = []
            for matrix_i in [1, 2, 3]:
                for matrix_j in [1, 2, 3]:
                    proposition = mapping_to_int[
                        f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"
                    ]
                    clause.append(proposition)
            formula.add_clause(clause)


# # teste 4: Repetição de valor no quadrante

# formula.add_clause([mapping_to_int[f"{1}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{2}_{1}_{2}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{4}_{2}_{1}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{4}_{3}_{3}_{1}_{1}"]])
# print("(Teste 4)")
# print(formula.solve())
# print(formula.get_model())

# # teste 5: Caso aceitável

# formula.add_clause([mapping_to_int[f"{1}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{2}_{1}_{2}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{4}_{2}_{1}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{5}_{3}_{3}_{1}_{1}"]])
# print("(Teste 5)")
# print(formula.solve())
# print(formula.get_model())


# NÃO REPETIÇÃO DENTRO DE UMA LINHA
for quadrant_i in [1, 2, 3]:
    for matrix_i in [1, 2, 3]:
        for value in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
            clause = []
            for quadrant_j in [1, 2, 3]:
                for matrix_j in [1, 2, 3]:
                    proposition = mapping_to_int[
                        f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"
                    ]
                    clause.append(proposition)
            formula.add_clause(clause)

# # teste 6:
# formula.add_clause([mapping_to_int[f"{1}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{2}_{1}_{2}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{4}_{1}_{2}_{1}_{2}"]])
# formula.add_clause([mapping_to_int[f"{4}_{1}_{3}_{1}_{3}"]])
# print("(Teste 6)")
# print(formula.solve())
# print(formula.get_model())

# # teste 7:
# formula.add_clause([mapping_to_int[f"{1}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{2}_{1}_{2}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{4}_{1}_{2}_{1}_{2}"]])
# formula.add_clause([mapping_to_int[f"{5}_{1}_{3}_{1}_{3}"]])
# print("(Teste 7)")
# print(formula.solve())
# print(formula.get_model())

# NÃO REPETIÇÃO DENTRO DE UMA COLUNA
for quadrant_j in [1, 2, 3]:
    for matrix_j in [1, 2, 3]:
        for value in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
            clause = []
            for quadrant_i in [1, 2, 3]:
                for matrix_i in [1, 2, 3]:
                    proposition = mapping_to_int[
                        f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"
                    ]
                    clause.append(proposition)
            formula.add_clause(clause)

# # teste 8: Repetição de valores em uma coluna
# formula.add_clause([mapping_to_int[f"{1}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{2}_{2}_{1}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{4}_{2}_{1}_{2}_{1}"]])
# formula.add_clause([mapping_to_int[f"{4}_{3}_{1}_{3}_{1}"]])
# print("(Teste 8)")
# print(formula.solve())
# print(formula.get_model())

# # teste 9:
# formula.add_clause([mapping_to_int[f"{1}_{1}_{1}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{2}_{2}_{1}_{1}_{1}"]])
# formula.add_clause([mapping_to_int[f"{4}_{2}_{1}_{2}_{1}"]])
# formula.add_clause([mapping_to_int[f"{5}_{3}_{1}_{3}_{1}"]])
# print("(Teste 9)")
# print(formula.solve())
# print(formula.get_model())

# # teste FINAL:
lines = {
    "line_1": ["5_1_1_1_1", "3_1_2_1_1", "7_1_2_1_2"],
    "line_2": ["6_2_1_1_1", "1_2_1_1_2", "9_2_2_1_2", "5_2_3_1_2"],
    "line_3": ["9_3_2_1_1", "8_3_3_1_1", "6_3_2_1_3"],
    "line_4": ["8_1_1_2_1", "6_1_2_2_2", "3_1_3_2_3"],
    "line_5": ["4_2_1_2_1", "8_2_1_2_2", "3_2_3_2_2", "1_2_3_2_3"],
    "line_6": ["7_3_1_2_1", "2_3_2_2_2", "6_3_3_2_3"],
    "line_7": ["6_1_2_3_1", "2_1_1_3_3", "8_1_2_3_3"],
    "line_8": ["4_2_1_3_2", "1_2_2_3_2", "9_2_3_3_2", "5_2_3_3_3"],
    "line_9": ["8_3_2_3_2", "7_3_2_3_3", "9_3_3_3_3"],
}

for value in lines.values():
    for proposition in value:
        clause = [mapping_to_int[proposition]]
        formula.add_clause(clause)


def absolute_position(square: str) -> int:
    abs_i = 3 * (int(square[6]) - 1) + int(square[2])
    abs_j = 3 * (int(square[8]) - 1) + int(square[4])
    return 9 * (abs_i - 1) + abs_j

def print_sudoku(squares: list[str]):
    top    = "┌───────┬───────┬───────┐"
    middle = "├───────┼───────┼───────┤"
    bottom = "└───────┴───────┴───────┘"
  
    print(top)
    for i in range(9):
        if i == 3 or i == 6:
            print(middle)
        line_output = "│"
        for j in range(9):
            line_output += f" {squares[i * 9 + j][0]}"
            if j % 3 == 2:
                line_output += " │"
        print(line_output)
    print(bottom)
    
# print("(Teste FINAL)")
# print(formula.solve())
# solution = formula.get_model()

# sudoku = {
#     "line_1": [],
#     "line_2": [],
#     "line_3": [],
#     "line_4": [],
#     "line_5": [],
#     "line_6": [],
#     "line_7": [],
#     "line_8": [],
#     "line_9": []
# }

# if solution is not None:
#   squares = []
#   positive_clauses = [u for u in solution if u > 0]
#   for clause in positive_clauses:
#     square = mapping_from_int[clause]
#     squares.append(square)


#   squares.sort(key = absolute_position)
  
#   print_sudoku(squares)

  # TESTE DE UNICIDADE DA SOLUÇÃO
  # anti_solution = [-u for u in solution if u > 0 ]
  # formula.add_clause(anti_solution)
  # print(formula.solve())
  # print(formula.get_model())