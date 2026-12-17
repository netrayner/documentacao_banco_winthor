# 📊 Tabela: PCLOGVARIAVEISPEDIDO

> **Descrição (Oracle):** Log de Variáveis do Pedido

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTLOG | DATE | Data do Log | OPERACIONAL | — |
| NUMPED | NUMBER(12,0) | Numero do Pedido | OPERACIONAL | — |
| NUMCAR | NUMBER(10,0) | Numero do Carregamento | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(12,0) | Numero da Transação | OPERACIONAL | — |
| OBSERVACAO | CLOB | Observação do Log | OPERACIONAL | — |
| ROTINA | VARCHAR2(30) | Nome da Rotina | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
