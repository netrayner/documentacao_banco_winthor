# 📊 Tabela: PCREMESSAPRODUCAOI

> **Descrição (Oracle):** Tabela de Itens da Remessa de produção gerada pela rotina 1605

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMREMESSA | NUMBER(20,0) | Identificador do ítem da remessa | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(20,0) | codido do produto | CHAVE PRIMÁRIA (PK) | — |
| QUANTIDADE | NUMBER(20,6) | Quantidade de itens inseridos na remessa | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(20) | NUMLOTE do produto , se houver | CHAVE PRIMÁRIA (PK) | — |
| QTINDUSTRIA | NUMBER(20,6) | Quantidade indústria de itens inseridos na remessa | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(250) | Descrição Curta | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(20,6) | Quantidade bloqueada | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Sequência de inserção | CHAVE PRIMÁRIA (PK) | — |
| NUMOP | NUMBER(8,0) | Num. Ordem Producao | OPERACIONAL | — |
| NUMSEQAP | NUMBER(20,0) | Num. Do Apontamento de Produção | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
