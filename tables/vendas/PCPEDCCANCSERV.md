# 📊 Tabela: PCPEDCCANCSERV

> **Descrição (Oracle):** Tabela p/ Armazenar inf. cancel. cupom fiscal

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCUPOM | NUMBER(10,0) | Número do cupom | CHAVE PRIMÁRIA (PK) | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Número de série | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| DATA | DATE | Data | OPERACIONAL | — |
| CODFUNC | NUMBER(10,0) | Código do funcionário | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda | OPERACIONAL | — |
| VENDAFECHADA | VARCHAR2(1) | Venda fechada | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do Pedido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
