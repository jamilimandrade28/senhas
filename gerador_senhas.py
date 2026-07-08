import random
import string

def gerar_senha(quantidade_numeros=5):
    """
    Gera uma senha aleatória contendo números e letras.
    
    Args:
        quantidade_numeros (int): Quantidade de números a incluir na senha (padrão: 5)
    
    Returns:
        str: Uma senha aleatória gerada
    """
    # Gera números aleatórios
    numeros = [str(random.randint(0, 9)) for _ in range(quantidade_numeros)]
    
    # Gera letras aleatórias (maiúsculas e minúsculas)
    letras = [random.choice(string.ascii_letters) for _ in range(quantidade_numeros)]
    
    # Combina números e letras
    caracteres = numeros + letras
    
    # Embaralha a ordem
    random.shuffle(caracteres)
    
    # Retorna a senha como string
    senha = ''.join(caracteres)
    return senha


def gerar_multiplas_senhas(quantidade=5, numeros_por_senha=5):
    """
    Gera múltiplas senhas.
    
    Args:
        quantidade (int): Quantidade de senhas a gerar (padrão: 5)
        numeros_por_senha (int): Números por senha (padrão: 5)
    
    Returns:
        list: Lista contendo as senhas geradas
    """
    senhas = [gerar_senha(numeros_por_senha) for _ in range(quantidade)]
    return senhas


if __name__ == "__main__":
    print("=== GERADOR DE SENHAS ===\n")
    
    # Gera uma única senha
    print("Gerando uma senha:")
    senha = gerar_senha()
    print(f"Senha: {senha}\n")
    
    # Gera múltiplas senhas
    print("Gerando 5 senhas:")
    senhas = gerar_multiplas_senhas()
    for i, senha in enumerate(senhas, 1):
        print(f"{i}. {senha}")
