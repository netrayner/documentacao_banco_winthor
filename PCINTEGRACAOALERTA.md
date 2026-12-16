# 📊 Tabela: PCINTEGRACAOALERTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(255) | Armazena o nome | OPERACIONAL | — |
| IDNOTIFICACAO | NUMBER(10,0) | Chave estrangeira pra a tabela da Notificação | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAONOTIFICACAO](PCINTEGRACAONOTIFICACAO.md) |
| TIPONOTIFICACAO | VARCHAR2(50) | Armazena a TIPONOTIFICACAO | OPERACIONAL | — |
| TIPOALERTA | VARCHAR2(50) | Armazena o TIPOALERTA | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Armazena o status do alerta | OPERACIONAL | — |
| IDROTASERVICO | NUMBER(10,0) | Vincula o alerta a rota | OPERACIONAL | — |
| IDFLUXO | NUMBER(10,0) | Vincula o alerta ao fluxo | OPERACIONAL | — |
| DATACRIACAO | DATE | Data de cadastro do alerta | OPERACIONAL | — |
| DATAULTIMOALERTA | DATE | Data do ultimo alerta | OPERACIONAL | — |
| MENSAGEMINFORMATIVA | VARCHAR2(4000) | Armazena uma mensagem padrão do alerta | OPERACIONAL | — |
| TEMPOMAXIMOSEMEXECUTAR | NUMBER(10,0) | Armazena o tempo em minutos | OPERACIONAL | — |
| ALERTADESTINATARIOS | VARCHAR2(4000) | Guarda a lista de destinatários separados por ; | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
