# 📊 Tabela: PCPOLITICACOMERCIAL

> **Descrição (Oracle):** Tabela de Log de alterações de politicas comerciais

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| PERCDESC1 | NUMBER(12,4) | 1º Desconto progressivo | OPERACIONAL | — |
| PERCDESC2 | NUMBER(12,4) | 2º Desconto progressivo | OPERACIONAL | — |
| PERCDESC3 | NUMBER(12,4) | 3º Desconto progressivo | OPERACIONAL | — |
| PERCDESC4 | NUMBER(12,4) | 4º Desconto progressivo | OPERACIONAL | — |
| PERCDESC5 | NUMBER(12,4) | 5º Desconto progressivo | OPERACIONAL | — |
| PERCDESC6 | NUMBER(12,4) | 6º Desconto progressivo | OPERACIONAL | — |
| PERCDESC7 | NUMBER(12,4) | 7º Desconto progressivo | OPERACIONAL | — |
| PERCDESC8 | NUMBER(12,4) | 8º Desconto progressivo | OPERACIONAL | — |
| PERCDESC9 | NUMBER(12,4) | 9º Desconto progressivo | OPERACIONAL | — |
| PERCDESC10 | NUMBER(12,4) | 10º Desconto progressivo | OPERACIONAL | — |
| PERCDESC | NUMBER(12,4) | Desconto pregressivo | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Custo reposição | OPERACIONAL | — |
| PERCACRES | NUMBER(12,6) | Percentual de acrescimo | OPERACIONAL | — |
| PTABELAFORNEC | NUMBER(12,6) | Preço fornecedor | OPERACIONAL | — |
| PERCREDPMC | NUMBER(12,4) | Percentual preço médio consumidor | OPERACIONAL | — |
| CUSTOFORNEC | NUMBER(12,6) | Custo fornecedor | OPERACIONAL | — |
| CUSTOPROXIMACOMPRA | NUMBER(18,6) | Custo proxima compra | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matricula do usuario logado | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Rotina que fez a alteração | OPERACIONAL | — |
| DATAALTER | DATE | Data da alteração | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| TABELA | VARCHAR2(30) | Tabela que disparou a trigger | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
