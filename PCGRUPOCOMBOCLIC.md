# 📊 Tabela: PCGRUPOCOMBOCLIC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Codigo sequencial | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(1) | Defini se o tipo da campanha L OU C | OPERACIONAL | — |
| DATAINI | DATE | Data inicial da vigência | OPERACIONAL | — |
| DATAFIM | DATE | Data final da vigência | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial da campanha | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(400) | Descroção da campanha | OPERACIONAL | — |
| QTMINCOMBO | NUMBER(6,0) | Indica a quantidade mínima de combos que devem ser vendidos para a campanha poder ser contemplada | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
