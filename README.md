# Auditoria de segurança de autenticação

**Projeto educacional DIO | Kali Linux e Medusa | Estudo técnico-documental e simulação defensiva**

## 1. Introdução

A autenticação constitui uma das principais fronteiras de proteção de sistemas de informação. Senhas previsíveis, ausência de limitação de tentativas e mecanismos insuficientes de monitoramento podem facilitar acessos indevidos. Este projeto investiga esses riscos nos contextos de FTP, aplicações web (DVWA) e SMB e demonstra, por meio de um modelo computacional local, como controles defensivos podem alterar o desfecho de eventos de autenticação.

## 2. Objetivos

Compreender as modalidades de ataques a credenciais; estudar as ferramentas e os protocolos propostos pela DIO; modelar controles de autenticação; interpretar resultados reproduzíveis; propor medidas de mitigação e documentar o trabalho em um repositório público.

## 3. Metodologia e escopo

Adotou-se a modalidade flexível prevista no enunciado da DIO: estudo documental acompanhado de simulação computacional. O estudo das ferramentas foi realizado a partir de documentação pública. A simulação foi executada em Python 3.13.5, sem conexões de rede, sem senhas reais ou arquivos de credenciais e sem interação com sistemas de terceiros. Os eventos são sintéticos e predeterminados. Kali Linux, Medusa, VirtualBox, Metasploitable 2 e DVWA são componentes do laboratório proposto, não ferramentas executadas neste experimento. Não houve validação de acessos reais, captura de tráfego ou teste de protocolos. O modelo não reproduz a implementação interna desses serviços.

## 4. Fundamentação técnica

O MITRE ATT&CK classifica a força bruta como T1110, distinguindo tentativas de adivinhação de senhas (T1110.001), quebra de senhas (T1110.002), pulverização de senhas (T1110.003) e reutilização de credenciais comprometidas (T1110.004). A adivinhação envolve tentativas de credenciais; a pulverização distribui tentativas entre contas; a quebra pode ocorrer offline; e a reutilização aproveita pares previamente comprometidos [1]. O projeto aborda conceitualmente as modalidades online, sem reproduzir operações de ataque em rede.

O Medusa é uma ferramenta modular de auditoria de autenticação em serviços remotos, disponível no Kali Linux [2]. Seu estudo permite compreender por que controles de autenticação devem resistir a tentativas automatizadas. O Nmap auxilia no inventário de serviços, enquanto Metasploitable 2 e DVWA são ambientes intencionalmente vulneráveis destinados ao aprendizado [3–5].

## 5. Arquitetura proposta

```mermaid
flowchart LR
  subgraph H[Computador físico — VirtualBox]
    K[Kali Linux / estação de auditoria] --- R[Rede host-only isolada]
    R --- M[Metasploitable 2 / FTP, DVWA, SMB]
  end
```

Em uma implantação futura, deve-se verificar o isolamento da rede, evitar adaptadores em modo bridge no alvo vulnerável, desabilitar encaminhamentos de portas e manter snapshots. Host-only permite comunicação com o host e não equivale, por si só, a isolamento absoluto. A versão e a arquitetura das VMs devem ser compatíveis com o equipamento.

## 6. Cenários estudados

| Cenário | Referência convencional | Risco estudado | Controle proposto |
|---|---|---|---|
| FTP | TCP 21 | Repetição de tentativas em uma conta; transmissão sem proteção no FTP tradicional | Limitação de tentativas, substituição por SFTP quando viável, restrição de acesso |
| DVWA | HTTP TCP 80 (configurável) | Automação de tentativas em formulários | Limitação por conta e contexto, MFA, HTTPS, mensagens genéricas |
| SMB | TCP 445; 139 em configurações legadas | Tentativas distribuídas entre contas e exposição de recursos | Segmentação, privilégios mínimos, políticas de autenticação e monitoramento transversal |

A enumeração de contas em SMB é analisada como risco de exposição de informações. Não foi realizada enumeração real. As portas são referências, não achados de uma varredura.

## 7. Simulação computacional

O script `scripts/simulacao.py` utiliza somente a biblioteca padrão do Python. Em vez de testar senhas, recebe uma sequência fixa de eventos representados por uma conta fictícia e um valor booleano que indica se a credencial hipotética seria aceita. Cada cenário é avaliado duas vezes, com os mesmos eventos: sem controles e com controles.

O modelo protegido aplica um limite didático de três falhas por conta ou cinco falhas no conjunto de contas durante a sequência observada. Se um evento de credencial válida passar por esses limites, exige-se um segundo fator abstrato, não apresentado no cenário. Os limites são escolhas experimentais e não parâmetros universais recomendados pelo NIST. Não há relógio, janela temporal, recuperação de conta, autenticação real ou implementação de MFA. Em produção, controles agregados precisam considerar risco de bloqueio abusivo e disponibilidade.

### Reprodução

Na raiz do repositório, com Python 3 instalado:

```bash
python3 scripts/simulacao.py
```

O comando gera `results/resultados.csv` e imprime a síntese. Para registrar a saída em um terminal compatível com shell POSIX:

```bash
python3 scripts/simulacao.py | tee results/execucao.txt
```

Não são necessários privilégios administrativos, dependências externas ou acesso à internet.

## 8. Resultados efetivamente obtidos no modelo

| Cenário | Configuração | Eventos | Falhas | Bloqueios | MFA pendente | Acessos modelados |
|---|---|---:|---:|---:|---:|---:|
| FTP | Sem controles | 6 | 5 | 0 | 0 | 1 |
| FTP | Com controles | 6 | 3 | 3 | 0 | 0 |
| DVWA | Sem controles | 5 | 4 | 0 | 0 | 1 |
| DVWA | Com controles | 5 | 3 | 2 | 0 | 0 |
| SMB | Sem controles | 4 | 3 | 0 | 0 | 1 |
| SMB | Com controles | 4 | 3 | 0 | 1 | 0 |
| Total | Sem controles | 15 | 12 | 0 | 0 | 3 |
| Total | Com controles | 15 | 9 | 5 | 1 | 0 |

Cada evento recebe exatamente uma classificação. MFA pendente significa que o acesso não foi concedido, não que um mecanismo MFA real tenha sido testado. O arquivo `results/execucao.txt` registra a saída efetiva do programa. As verificações internas de consistência foram aprovadas.

## 9. Discussão

Nos cenários FTP e DVWA, o limite por conta bloqueou os eventos posteriores às três falhas. No cenário SMB, as falhas distribuídas não atingiram os limites definidos e a credencial hipoteticamente válida foi contida pela exigência abstrata do segundo fator. A simulação evidencia a complementaridade dos controles, mas não mede sua eficácia em sistemas reais. A redução de três para zero acessos modelados é consequência das premissas determinísticas, não uma taxa de proteção generalizável. O limite agregado foi incluído no modelo, mas não teve efeito isolado nos eventos escolhidos. Também não se isolou o efeito de cada controle em um desenho fatorial.

## 10. Recomendações de mitigação

As recomendações consideram a OWASP e as diretrizes de identidade digital do NIST [6–7].

- Adotar senhas longas e exclusivas, bloquear senhas conhecidamente comprometidas e utilizar armazenamento seguro de verificadores de senha.
- Implementar MFA quando suportado pela arquitetura, preferencialmente resistente a phishing conforme o risco.
- Limitar tentativas de autenticação por conta e sinais de contexto, evitando que bloqueios sejam utilizados para negar serviço a usuários legítimos.
- Monitorar falhas repetidas, padrões distribuídos entre contas e alterações anormais de acesso; não registrar senhas ou tokens nos logs.
- Proteger o transporte de credenciais, utilizar HTTPS em aplicações web e substituir FTP convencional por alternativas criptografadas.
- Restringir SMB a segmentos autorizados, atualizar sistemas e adotar permissões mínimas; evitar exposição de serviços legados.
- Revisar periodicamente a efetividade dos controles e estabelecer procedimentos de resposta e recuperação.

## 11. Ética, governança e responsabilidade

Testes de segurança pressupõem autorização e delimitação de escopo. A publicação de um portfólio técnico não deve expor dados pessoais, segredos, credenciais, identificadores sensíveis ou evidências de terceiros. O estudo mantém essa separação utilizando exclusivamente eventos sintéticos, sem interação com serviços reais. A dimensão jurídica é complementar à análise técnica, sem constituir parecer sobre um caso concreto.

## 12. Aprendizados e conclusão

O exercício permite distinguir padrões de ataques a credenciais, reconhecer o papel de ferramentas de auditoria e compreender como os controles defensivos se complementam. A análise também demonstra a importância de documentar premissas, limites e evidências de forma verificável. O projeto conclui a modalidade documental e simulada do desafio, sem pretensão de equivalência a um pentest de FTP, DVWA ou SMB efetivamente executado.

## 13. Estrutura do repositório

- `README.md` — relatório técnico principal.
- `scripts/simulacao.py` — modelo defensivo reproduzível.
- `results/resultados.csv` — resultados gerados pelo script.
- `results/execucao.txt` — registro textual da execução.
- `docs/metodologia.md` — protocolo de reprodução e limitações.
- `docs/mitigacao.md` — matriz de controles e indicadores.
- `.gitignore` — exclusão preventiva de arquivos locais e sensíveis.

## 14. Referências

1. MITRE. [ATT&CK: Brute Force (T1110)](https://attack.mitre.org/techniques/T1110/).
2. KALI LINUX. [Medusa — Kali Linux Tools](https://www.kali.org/tools/medusa/).
3. RAPID7. [Metasploitable 2](https://docs.rapid7.com/metasploit/metasploitable-2/).
4. DVWA. [Damn Vulnerable Web Application — repositório oficial](https://github.com/digininja/DVWA).
5. NMAP. [Reference Guide](https://nmap.org/book/man.html).
6. OWASP. [Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).
7. NIST. *Digital Identity Guidelines: Authentication and Authenticator Management*. SP 800-63B-4, 2025. [Texto oficial](https://pages.nist.gov/800-63-4/sp800-63b.html).

Enunciado de referência: DIO, desafio de projeto sobre força bruta de senhas com Medusa e Kali Linux, conforme instruções disponibilizadas ao estudante. As videoaulas e o slide integral não foram avaliados neste estudo.
