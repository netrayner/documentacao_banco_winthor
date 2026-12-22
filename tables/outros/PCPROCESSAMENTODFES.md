# 📊 Tabela: PCPROCESSAMENTODFES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Numero da transação do documento | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(1) | Tipo de movimentação do documento(E= Entrada/ S=Saida | OPERACIONAL | — |
| TIPODOC | VARCHAR2(4) | Tipo do documento(Valores: NFE, CTE, MDFE, CCE) | OPERACIONAL | — |
| STATUS | VARCHAR2(100) | Valores: CANCELADO, APROVADO, EM_PROCESSAMENTO, REPROVADO_LOCAL, REPROVADO_SEFAZ | OPERACIONAL | — |
| DATAHORA | DATE | Data e hora que o documento recebeu este status | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
