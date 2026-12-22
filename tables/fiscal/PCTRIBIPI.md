# 📊 Tabela: PCTRIBIPI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto. | CHAVE PRIMÁRIA (PK) | — |
| CODSITTRIBIPIENT | NUMBER(3,0) | Código da Situação Tributária de IPI nas Entradas. | OPERACIONAL | — |
| CODSITTRIBIPISAID | NUMBER(3,0) | Código da Situação Tributária de IPI nas Saídas. | OPERACIONAL | — |
| CODFIGURAIPI | NUMBER(8,0) | Código da Figura Tributária | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
