# 📊 Tabela: PCEMPCONSOLIDACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDEMPCONSOL | NUMBER(8,0) | PK, código incrementado pela sequência DEFSEQ_PCEMPCONSOLIDACAO | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial informada na rotina 2132 | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| ANO | NUMBER(4,0) | Ano informado na rotina 2132 | OPERACIONAL | — |
| CNPJEMP | VARCHAR2(14) | CNPJ da empresa | OPERACIONAL | — |
| CODIGOEMP | VARCHAR2(15) | Código da empresa informado pelo usuário | OPERACIONAL | — |
| RAZAOSOCIAL | VARCHAR2(50) | Razão social da empresa | OPERACIONAL | — |
| DTINICIOCONSOLIDACAO | DATE | data de início da consololidação ref. ano apurado | OPERACIONAL | — |
| DTFIMCONSOLIDACAO | DATE | data final da consololidação ref. ano apurado | OPERACIONAL | — |
| PERCCONSOLIDADO | NUMBER(12,4) | percentual da consololidação ref. ano apurado | OPERACIONAL | — |
| CODPAIS | NUMBER(6,0) | Código do país | CHAVE ESTRANGEIRA (FK) | [PCPAIS](PCPAIS.md) |
| PERCPARTACIONARIA | NUMBER(12,4) | percentual acionária ref. Ano apurado | OPERACIONAL | — |
| DTINIESCRITURAR | DATE | data de início da escrituração ref. ano apurado | OPERACIONAL | — |
| DTFIMESCRITURAR | DATE | data final da escrituração ref. ano apurado | OPERACIONAL | — |
| TEMEVENTOSOCIETARIO | VARCHAR2(1) | indica se tem evento societário ref. ano apurado | OPERACIONAL | — |
| EVENTOSOCIETARIO | NUMBER(6,0) | código do evento societário | OPERACIONAL | — |
| DTEVENTOSOCIETARIO | DATE | data do evento societário | OPERACIONAL | — |
| CONDICAOEMPRESA | NUMBER(6,0) | condição da empresa | OPERACIONAL | — |
| PERCEMPPARTICIPANTE | NUMBER(12,4) | percentual do participante ref. ano apurado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
