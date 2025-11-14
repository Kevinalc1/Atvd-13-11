nome = None
idade = None

try:
    idade_str = input("Digite a idade: ")
    idade = float(idade_str)
except ValueError:
    print("Erro: A idade deve ser um número. O valor não foi salvo.") 
try:
    nome_input = input("Digite o nome: ")
    if not nome_input.strip():
        raise ValueError("O nome não pode estar vazio.")
    if any(char.isdigit() for char in nome_input):
        raise ValueError("O nome não deve conter números.")
    nome = nome_input 
except ValueError as e: 
    print(f"Erro: {e} O valor não foi salvo.")
