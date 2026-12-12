# Protocolo metodológico

1. Utilizar Python 3 e executar `python3 scripts/simulacao.py` a partir da raiz.
2. Conferir se os seis registros do CSV correspondem aos valores apresentados no README.
3. Verificar a igualdade entre eventos e a soma das quatro categorias de desfecho.
4. Comparar os pares de configurações para cada cenário mantendo os eventos fixos.

O desenho é determinístico, sem amostragem aleatória, sem chamadas de rede e sem autenticação real. As categorias representam desfechos abstratos. O limite agregado não é isoladamente exercitado. Não se medem latência, taxa real de detecção, disponibilidade, falsos positivos, eficácia de MFA ou comportamento de protocolos. Para experimentos futuros autorizados, registrar versões, escopo, data, condições iniciais, evidências e critérios de interrupção. Não publicar credenciais ou registros sensíveis.
