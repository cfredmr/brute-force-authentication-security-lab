"""Modelo didático de controles de autenticação; sem rede, senhas ou alvos reais."""
from pathlib import Path
import csv
from collections import Counter

# Eventos sintéticos: (conta fictícia, resultado que ocorreria sem controle).
# 'valida' representa uma credencial hipoteticamente correta, não uma senha.
CENARIOS = {
    'FTP': [('A', False)] * 5 + [('A', True)],
    'DVWA': [('B', False)] * 4 + [('B', True)],
    'SMB': [('A', False), ('B', False), ('C', True), ('D', False)],
}

def avaliar(eventos, protegido):
    falhas = Counter()
    total_falhas = 0
    resultados = Counter()
    for conta, valida in eventos:
        if protegido and (falhas[conta] >= 3 or total_falhas >= 5):
            resultados['bloqueios'] += 1
        elif not valida:
            falhas[conta] += 1
            total_falhas += 1
            resultados['falhas'] += 1
        elif protegido:
            # Modelo abstrato: segundo fator exigido, mas não apresentado.
            resultados['mfa_pendente'] += 1
        else:
            resultados['acessos'] += 1
    return [len(eventos)] + [resultados[k] for k in ('falhas','bloqueios','mfa_pendente','acessos')]

def main():
    destino = Path(__file__).resolve().parents[1] / 'results' / 'resultados.csv'
    linhas = []
    for nome, eventos in CENARIOS.items():
        for protegido in (False, True):
            valores = avaliar(eventos, protegido)
            assert valores[0] == sum(valores[1:])
            linhas.append([nome, 'com_controles' if protegido else 'sem_controles', *valores])
    assert [l[-1] for l in linhas] == [1,0,1,0,1,0]
    with destino.open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['cenario','configuracao','eventos','falhas','bloqueios','mfa_pendente','acessos'])
        w.writerows(linhas)
    for linha in linhas: print(*linha, sep=' | ')
    print('Verificações de consistência: OK')

if __name__ == '__main__':
    main()
