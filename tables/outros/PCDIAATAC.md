# 📊 Tabela: PCDIAATAC

> **Descrição (Oracle):** Dias de atacado

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(8,0) | Sequencial do registro | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| DIAATAC | DATE | Dia do atacado | OPERACIONAL | — |
| NOMEDIAATAC | VARCHAR2(40) | Descrição da promoção | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Usuário do lançamento | OPERACIONAL | — |
| DTLANC | DATE | Data de lançamento | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Usuário do cancelamento | OPERACIONAL | — |
| MOTIVOCANCEL | VARCHAR2(80) | Motivo do cancelamento | OPERACIONAL | — |
| CODDEPTO | NUMBER(6,0) | Código do Departamento | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da Seção | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(6,0) | Código da categoria | OPERACIONAL | — |
| CODSUBCATEGORIA | NUMBER(6,0) | Código da Subcategoria | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
