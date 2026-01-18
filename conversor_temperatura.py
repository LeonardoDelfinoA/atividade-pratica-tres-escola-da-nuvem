# Conversor de Temperatura

CONVERSOES = {
    ('C', 'F'): lambda c: (c * 9/5) + 32,
    ('C', 'K'): lambda c: c + 273.15,
    ('F', 'C'): lambda f: (f - 32) * 5/9,
    ('F', 'K'): lambda f: (f - 32) * 5/9 + 273.15,
    ('K', 'C'): lambda k: k - 273.15,
    ('K', 'F'): lambda k: (k - 273.15) * 9/5 + 32,
}


def converter(valor, origem, destino):
    origem = origem.upper()
    destino = destino.upper()
    if origem == destino:
        return valor
    key = (origem, destino)
    if key not in CONVERSOES:
        raise ValueError('Conversao nao suportada')
    return CONVERSOES[key](valor)


def main():
    # Exemplo de conversoes para teste automatico
    valor_ex = 25.0
    origem_ex = 'C'
    destino_ex = 'F'
    resultado = converter(valor_ex, origem_ex, destino_ex)

    print('Conversor de Temperatura')
    print(f'Entrada: {valor_ex} {origem_ex}')
    print(f'Saida: {resultado:.2f} {destino_ex}')


if __name__ == '__main__':
    main()
