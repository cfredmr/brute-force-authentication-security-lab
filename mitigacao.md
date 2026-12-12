# Matriz de mitigação

| Risco | Controle | Evidência defensiva a verificar futuramente |
|---|---|---|
| Tentativas repetidas | Limitação de frequência | Eventos limitados e alertas por conta |
| Tentativas distribuídas | Correlação de eventos entre contas | Alertas de padrões anormais |
| Credencial comprometida | MFA e recuperação segura | Registros de desafio e acesso negado |
| Exposição de credenciais | Transporte criptografado | Configuração e validação de protocolos |
| Exposição de SMB | Segmentação e privilégio mínimo | Regras de acesso e revisão de permissões |
| Bloqueios abusivos | Limites proporcionais e recuperação | Disponibilidade e falsos positivos |

Referências: OWASP Authentication Cheat Sheet e NIST SP 800-63B-4 (links no README). Os indicadores são sugestões para validação futura, não resultados medidos.
