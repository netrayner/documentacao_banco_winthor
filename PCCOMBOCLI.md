# 📊 Tabela: PCCOMBOCLI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Codigo sequencial | OPERACIONAL | — |
| PERDESC | NUMBER(18,6) | Porcentagem consedida de desconto | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Codigo do produto | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente | OPERACIONAL | — |
| CODCOMBO | NUMBER(10,0) | Codigo da campanha | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial | OPERACIONAL | — |
| DATA | DATE | data da utilização | OPERACIONAL | — |
| CODGRUPOCOMBO | NUMBER(10,0) | codigo do grupo de campanha | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | numero sequencial do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(20,0) | Numero do pedido | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR | NUMBER(20,0) | Indica o código da embalagem do produto | OPERACIONAL | — |
| QT | NUMBER(6,0) | Indica a quantidade do item incluso | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
