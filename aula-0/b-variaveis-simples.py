# Variáveis no Python são tipadas automaticamente pelo valor atribuído.
# Tipos primitivos: int, float, str, bool

minha_variavel = 5

# Convenção de nomenclatura: snake_case
# Operadores: + - * /  //  %  **
#             adição, subtração, multiplicação, divisão,
#             divisão inteira, módulo (resto), potência

minha_segunda_variavel = minha_variavel - 2

# Conversão de tipos: int(), float(), str()
# Necessário ao misturar tipos — concatenar str + int causa TypeError.
# Alternativa mais comum: f-strings  →  f"resultado: {minha_segunda_variavel}"

numero_em_string = str(minha_segunda_variavel)

# type(variavel) retorna o tipo de qualquer variável.
