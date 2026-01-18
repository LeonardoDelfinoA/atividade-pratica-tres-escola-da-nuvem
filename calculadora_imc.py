# Calculadora de IMC

def calcular_imc(peso, altura):
    if altura <= 0:
        raise ValueError("Altura deve ser maior que zero")
    imc = peso / (altura ** 2)
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 25:
        classificacao = "Peso normal"
    elif imc < 30:
        classificacao = "Sobrepeso"
    else:
        classificacao = "Obeso"
    return imc, classificacao


def main():
    # Valores de exemplo para execucao nao interativa
    peso_exemplo = 70.0  # kg
    altura_exemplo = 1.75  # m
    imc, classificacao = calcular_imc(peso_exemplo, altura_exemplo)

    print("Calculadora de IMC")
    print(f"Peso: {peso_exemplo:.2f} kg")
    print(f"Altura: {altura_exemplo:.2f} m")
    print(f"IMC: {imc:.2f}")
    print(f"Classificacao: {classificacao}")


if __name__ == '__main__':
    main()
