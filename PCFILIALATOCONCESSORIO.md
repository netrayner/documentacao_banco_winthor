# 📊 Tabela: PCFILIALATOCONCESSORIO

> **Descrição (Oracle):** Tabela de atos concessórios

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial do ato acessorio | OPERACIONAL | — |
| NPROC | VARCHAR2(60) | Descricao do ato acessorio | OPERACIONAL | — |
| INDPROC | NUMBER(1,0) | Indica o processo a ser realizado | OPERACIONAL | — |
| TPATO | NUMBER(2,0) | Tipo de ato Concessório | OPERACIONAL | — |
| CODATOCONCESSORIO | NUMBER(8,0) | Código do ato acessorio | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
