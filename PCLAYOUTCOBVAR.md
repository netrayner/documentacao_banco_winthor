# 📊 Tabela: PCLAYOUTCOBVAR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NOME | VARCHAR2(50) | Nome | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(200) | Descrição | OPERACIONAL | — |
| CODPROCESSO | NUMBER | Codigo do processo | OPERACIONAL | — |
| NATUREZAOPERACAO | VARCHAR2(2) | Indica que layout pode usar a variável: de remessa (RM), de retorno (RT) ou dos dois (RR) | OPERACIONAL | — |
| TIPOCONTEUDO | VARCHAR2(4) | Tipo do conteúdo | OPERACIONAL | — |
| CONTEUDO | VARCHAR2(2000) | De qual tabela e campo ou SQL é obtido o valor da variável. | OPERACIONAL | — |
| TIPODADOS | VARCHAR2(2) | Tipo de dados | OPERACIONAL | — |
| TABELASIS | VARCHAR2(100) | Tabela | OPERACIONAL | — |
| COLUNASIS | VARCHAR2(100) | Coluna | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
