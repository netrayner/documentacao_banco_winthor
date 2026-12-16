# 📊 Tabela: PCESTFILIALDEPOSITO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Numero da transação de entrada | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial do produto | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Codigo do produto | CHAVE PRIMÁRIA (PK) | — |
| QTEST | NUMBER(22,8) | Quantidade de estoque contabil na filial | OPERACIONAL | — |
| QTESTGER | NUMBER(22,8) | Quantidade de estoque gerencial na filial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
