# 📊 Tabela: PCLOGBORDERO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| RECNUM | NUMBER(8,0) | Chave estrangeria com a PCLANC, para garantir que o lançamento existe. | OPERACIONAL | — |
| NUMBORDERO | NUMBER(6,0) | Campo para indicar a qual borderô o lançamento pertence. | OPERACIONAL | — |
| OPERACAO | VARCHAR2(15) | Indica operação realizada sobre o borderô. | OPERACIONAL | — |
| DATAOPERACAO | DATE | Data em que a operação de borderô foi executada. | OPERACIONAL | — |
| DESCRICAOOPERACAO | VARCHAR2(120) | Descrição longa da operação realizada no borderô. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
