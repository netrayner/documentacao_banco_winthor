# 📊 Tabela: PCFATCHAVENFE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CHAVENFE | VARCHAR2(44) | Chave NFE importada pelo xml de venda | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero de transação de venda gerado apos importação de XML de venda | OPERACIONAL | — |
| DTHRCRIACAO | DATE | Data de criacao | OPERACIONAL | — |
| ROTINA | VARCHAR2(30) | Rotina que inseriu a NF | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de entrada/devolução | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
