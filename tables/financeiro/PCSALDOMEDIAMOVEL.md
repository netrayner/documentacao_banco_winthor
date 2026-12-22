# 📊 Tabela: PCSALDOMEDIAMOVEL

> **Descrição (Oracle):** Tabela de controle de saldos por média movel.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código Filial do saldo em questão. | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Ano do saldo em questão. | CHAVE PRIMÁRIA (PK) | — |
| MES | NUMBER(2,0) | Mês do saldo em questão. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código Produto do saldo em questão. | CHAVE PRIMÁRIA (PK) | — |
| QTBASEST | NUMBER(20,6) | Qtde em estoque do produto. | OPERACIONAL | — |
| VLUNITBASEST | NUMBER(16,4) | Valor unitário da base ST do produto. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
