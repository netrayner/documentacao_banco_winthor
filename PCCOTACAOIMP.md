# 📊 Tabela: PCCOTACAOIMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCOTACAO | NUMBER(8,0) | Número da cotação | CHAVE PRIMÁRIA (PK) | — |
| DTINIVIGENCIA | DATE | Data do início da vigência | OPERACIONAL | — |
| DTFIMVIGENCIA | DATE | Data fim da vigência | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código do funonário que efetuou o cadastro | OPERACIONAL | — |
| CODROTINA | NUMBER(8,0) | Código da rotina que efetuou o cadastro | OPERACIONAL | — |
| SITUACAO | CHAR(1) | Situação do pedido (Aberto/Fechado/Ambos) | OPERACIONAL | — |
| DTFECHAMENTO | DATE | Data de fechamento da cotação | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(4000) | Observação referente a cotação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
