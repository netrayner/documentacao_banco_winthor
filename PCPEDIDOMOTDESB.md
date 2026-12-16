# 📊 Tabela: PCPEDIDOMOTDESB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| ACAO | VARCHAR2(1) | Ação que esta sendo realizada | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matricula do usuário que esta fazendo a ação | OPERACIONAL | — |
| DTACAO | DATE | Data e hora da ação | OPERACIONAL | — |
| ROTINACAD | VARCHAR2(13) | Rotina que fez a ação | OPERACIONAL | — |
| MOTIVO | VARCHAR2(200) | Motivo do bloqueio | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
