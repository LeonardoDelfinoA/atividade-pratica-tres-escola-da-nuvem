# Verificador de Ano Bissexto

def eh_bissexto(ano):
    if ano % 4 != 0:
        return False
    if ano % 100 != 0:
        return True
    return ano % 400 == 0


def main():
    exemplo_ano = 2024
    resultado = eh_bissexto(exemplo_ano)

    print('Verificador de Ano Bissexto')
    print(f'Ano: {exemplo_ano}')
    print(f'Bissexto: {resultado}')


if __name__ == '__main__':
    main()
