import os
import runpy

script_dir = os.path.dirname(os.path.abspath(__file__))
modules = [
    'classificador_idade.py',
    'calculadora_imc.py',
    'conversor_temperatura.py',
    'verificador_bissexto.py',
]


def main():
    print('Executando exercicios da pasta atividade-pratica-tres-escola-da-nuvem\n')
    for m in modules:
        path = os.path.join(script_dir, m)
        print(f'--- Executando: {m} ---')
        runpy.run_path(path, run_name='__main__')
        print()


if __name__ == '__main__':
    main()
