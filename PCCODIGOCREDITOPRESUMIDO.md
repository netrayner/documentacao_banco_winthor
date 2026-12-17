# 📊 Tabela: PCCODIGOCREDITOPRESUMIDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CCREDPRES | NUMBER(5,0) | Código de classificação do crédito presumido | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(500) | Descrição da classificação do crédito presumido | OPERACIONAL | — |
| USADONF | VARCHAR2(3) | Indica se aplica a nota fiscal | OPERACIONAL | — |
| USADOEVENTO | VARCHAR2(3) | Indica se aplica a evento | OPERACIONAL | — |
| DEDUZCREDPRES | VARCHAR2(3) | Indica se deduz crédito presumido | OPERACIONAL | — |
| GCBSCREDPRES | VARCHAR2(3) | Indica se gera o grupo gCBSCredPres | OPERACIONAL | — |
| GIBSCREDPRES | VARCHAR2(3) | Indica se gera o grupo gIBSCredPres | OPERACIONAL | — |
| CCLASSTRIBREF | VARCHAR2(60) | Indica a referencia a qual cClassTrib se aplica a regra | OPERACIONAL | — |
| DINIVIGCBS | DATE | Data de inicio de vigência para CBS | OPERACIONAL | — |
| DFIMVIGCBS | DATE | Data final de vigência para CBS | OPERACIONAL | — |
| DINIVIGIBS | DATE | Data de inicio de vigência para IBS | OPERACIONAL | — |
| DFIMVIGIBS | DATE | Data final de vigência para IBS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
