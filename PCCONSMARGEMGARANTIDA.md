# 📊 Tabela: PCCONSMARGEMGARANTIDA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| MES | VARCHAR2(2) | Mês da consolidação | CHAVE PRIMÁRIA (PK) | — |
| ANO | VARCHAR2(4) | Ano da consolidação | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | CHAVE PRIMÁRIA (PK) | — |
| VLRVERBA | NUMBER(18,6) | Valor em verbas | OPERACIONAL | — |
| VLRDESPESA | NUMBER(18,6) | Valor das despesas | OPERACIONAL | — |
| VLRCUSTO | NUMBER(18,6) | Valor do custo | OPERACIONAL | — |
| VLRFATURAMENTO | NUMBER(18,6) | Valor faturamento | OPERACIONAL | — |
| VLRDESCONTOCOMERCIAL | NUMBER(18,6) | Valor desconto comercial | OPERACIONAL | — |
| VLRLIVREDEBITO | NUMBER(18,6) | Valor livre de débito | OPERACIONAL | — |
| VLRLIQUIDO | NUMBER(18,6) | Valor líquido | OPERACIONAL | — |
| VLRDESCONTO | NUMBER(18,6) | Valor do desconto | OPERACIONAL | — |
| PERCMARGEM | NUMBER(18,6) | Percentual de margem | OPERACIONAL | — |
| PERCMARGEMVERBA | NUMBER(18,6) | Percentual margem verba | OPERACIONAL | — |
| PERCMARGEMCOMDESPESA | NUMBER(18,6) | Percentual da margem com despesa | OPERACIONAL | — |
| VLRACERTOMARGEMACORDADA | NUMBER(18,6) | Valor acerto margem acordada | OPERACIONAL | — |
| PERCMARGEMGARANTIDA | NUMBER(18,6) | Percentual da margem garantida | OPERACIONAL | — |
| DATAAPURACAO | DATE | Data de apuração do registro | OPERACIONAL | — |
| CODUSUARIO | NUMBER(6,0) | Código do usuário | OPERACIONAL | — |
| USUARIO | VARCHAR2(100) | Nome do usuário | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
