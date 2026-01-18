# Classificador de Idade

def classificar_idade(idade):
    if idade < 0:
        return "Idade invalida"
    if idade <= 12:
        return "Crianca"
    if idade <= 17:
        return "Adolescente"
    if idade <= 59:
        return "Adulto"
    return "Idoso"


def main():
    # Usamos um valor de exemplo para permitir execucao nao interativa nos testes
    exemplo_idade = 30
    categoria = classificar_idade(exemplo_idade)
    print("Classificador de Idade")
    print(f"Idade: {exemplo_idade}")
    print(f"Categoria: {categoria}")


if __name__ == '__main__':
    main()
