# 📊 Tabela: PCRELCAMPOSSELESP

> **Descrição (Oracle):** Gerador de relatório fiscal

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODRELATORIO | NUMBER(4,0) | CÓDIGO DO RELATORIO | OPERACIONAL | — |
| CODCAMPO | NUMBER(6,0) | CÓDIGO DO CAMPO | CHAVE PRIMÁRIA (PK) | — |
| NOMECAMPO | VARCHAR2(100) | NOME DO CAMPO DA TABELA | OPERACIONAL | — |
| FUNCAO | VARCHAR2(5) | FUNÇÃO DE AGRUPAMENTO DOS CAMPOS | OPERACIONAL | — |
| ORDEM | NUMBER(4,0) | ORDEM DOS CAMPOS QUE IRÃO SAIR NO RELATORIO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
