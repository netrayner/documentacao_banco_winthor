# 📊 Tabela: PCMSGERROWTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Numero da transação, vinculado com PCNFSAID e PCNFENT. | OPERACIONAL | — |
| CODMSG | NUMBER(10,0) | Código da mensagem. | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(1000) | Descrição da mensagem de erro. | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(1) | Tipo da movimentação. 'E' para entrada e 'S' para saída. | OPERACIONAL | — |
| OPERACAO | VARCHAR2(100) | Identificação da operação que gravou a mensagem. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
