# 📊 Tabela: PCCIAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Cód.Filial da apuração. | CHAVE PRIMÁRIA (PK) | — |
| MES | NUMBER(2,0) | Mes de apuração. | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Ano de Apuração. | CHAVE PRIMÁRIA (PK) | — |
| VLSAIDASTRIBUTADAS | NUMBER(16,2) | Total das saídas tributadas. | OPERACIONAL | — |
| VLTOTALSAIDAS | NUMBER(16,2) | Total das saidas. | OPERACIONAL | — |
| VLCREDITO | NUMBER(16,2) | Valor do crédito. | OPERACIONAL | — |
| VLBASECREDITO | NUMBER(16,2) | Valor base para calculo. | OPERACIONAL | — |
| APURADO | VARCHAR2(1) | Indica se foi apurado. | OPERACIONAL | — |
| FRACAO | VARCHAR2(6) | Valor da Fração. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
