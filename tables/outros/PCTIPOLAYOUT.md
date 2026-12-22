# 📊 Tabela: PCTIPOLAYOUT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(8,0) | Código do tipo layout | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Descrição do tipo do layout | OPERACIONAL | — |
| TIPO | VARCHAR2(5) | Tipo do layout | OPERACIONAL | — |
| CODLAYOUT | NUMBER(8,0) | Código do layout | CHAVE ESTRANGEIRA (FK) | [PCLAYOUTBAIXACRED](../financeiro/PCLAYOUTBAIXACRED.md) |
| ORDEMPROCESSAMENTO | NUMBER(3,0) | Ordem de processamento do arquivo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
