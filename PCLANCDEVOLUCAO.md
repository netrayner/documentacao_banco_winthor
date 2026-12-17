# 📊 Tabela: PCLANCDEVOLUCAO

> **Descrição (Oracle):** Gravar histórico de movimentações de devolução no contas a pagar

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| RECNUM | NUMBER(8,0) | Número do título | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de entrada | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de saída | OPERACIONAL | — |
| VALOR | NUMBER(18,6) | Valor da devolução | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do cadastro | OPERACIONAL | — |
| DTESTORNO | DATE | Data do estorno | OPERACIONAL | — |
| ROTINACAD | NUMBER(6,0) | Rotina que fez o cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
