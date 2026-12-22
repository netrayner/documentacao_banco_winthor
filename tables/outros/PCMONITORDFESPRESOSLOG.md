# 📊 Tabela: PCMONITORDFESPRESOSLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Transação do documento | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(2) | Tipo da movimentação (entrada ou saida) | OPERACIONAL | — |
| TIPODOC | VARCHAR2(2) | Tipo do documento (NF, CT, MD) | OPERACIONAL | — |
| DATA | DATE | Data do registro | OPERACIONAL | — |
| LOG | VARCHAR2(2000) | Mensagem do log | OPERACIONAL | — |
| TERMINAL | VARCHAR2(64) | Terminal que foi inserido registro | OPERACIONAL | — |
| MAQUINA | VARCHAR2(64) | Maquina onde foi feita interação no registro | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(64) | Programa ou rotina | OPERACIONAL | — |
| OSUSER | VARCHAR2(64) | Usuário do sistema operacional | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
