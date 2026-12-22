# 📊 Tabela: PCTABELACOMPLELGPD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTABELACOMPLE | NUMBER(8,0) | Identificador único | CHAVE PRIMÁRIA (PK) | — |
| CODTABELA | NUMBER(8,0) | Código que referência a tabela PCTABELALGPD | CHAVE ESTRANGEIRA (FK) | [PCTABELALGPD](PCTABELALGPD.md) |
| TABELA | VARCHAR2(40) | Tabela elegivél ao LGPD | OPERACIONAL | — |
| CAMPOCHAVE | VARCHAR2(40) | Campo que é chave primaria da tabela | OPERACIONAL | — |
| CAMPOCHAVEPAI | VARCHAR2(40) | Campo chave que relaciona a tabela pai | OPERACIONAL | — |
| HASH | VARCHAR2(32) | Hash para garantir a fidelidade do dados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
