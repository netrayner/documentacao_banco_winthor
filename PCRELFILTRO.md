# 📊 Tabela: PCRELFILTRO

> **Descrição (Oracle):** Gerador de relatório fiscal

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODRELATORIO | NUMBER(4,0) | Código do relatorio | OPERACIONAL | — |
| CODFILTRO | NUMBER(6,0) | Código do filtro | CHAVE PRIMÁRIA (PK) | — |
| NOMECAMPO | VARCHAR2(100) | Nome do campo da tabela | OPERACIONAL | — |
| OPERADOR | VARCHAR2(20) | Operador da clausula where | OPERACIONAL | — |
| VALOR | VARCHAR2(100) | Valor do filtro referente ao campo selecionado | OPERACIONAL | — |
| OPERADORLOGICO | VARCHAR2(3) | Operador logico (and, or) | OPERACIONAL | — |
| ORDEM | NUMBER(4,0) | ORDEM DO FILTRO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
