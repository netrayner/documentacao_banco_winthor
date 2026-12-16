# 📊 Tabela: PCLOGDELETEDADOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TABELA | VARCHAR2(40) | Nome da tabela que sofreu deleção | OPERACIONAL | — |
| TRANSACAO | NUMBER(10,0) | Chave da linha que sofreu deleção | OPERACIONAL | — |
| USUARIO | VARCHAR2(40) | Funcionário OS que fez a deleção. | OPERACIONAL | — |
| ARQUIVO | CLOB | Container que armazena o insert da deleção. | OPERACIONAL | — |
| DTDELETE | DATE | Data da deleção | OPERACIONAL | — |
| MOVIMENTACAO | VARCHAR2(1) | Tipo de movimentação, E ou S | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Rotina que solicitou deleção | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
