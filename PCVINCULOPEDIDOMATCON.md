# 📊 Tabela: PCVINCULOPEDIDOMATCON

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDVINCULO | VARCHAR2(50) | Identificador do vínculo, utilizado o valor do PCPEDC.NUMPEDHUBE | CHAVE PRIMÁRIA (PK) | — |
| NUMPEDTV7 | NUMBER(10,0) | Número do pedido TV7 gerado pela api | OPERACIONAL | — |
| NUMPEDTV8 | NUMBER(10,0) | Número do pedido gerado offline pelo servidor de faturamento - varejo | OPERACIONAL | — |
| DTPEDIDOTV7 | DATE | Data do pedido TV7 gerado pela Api | OPERACIONAL | — |
| DTPEDIDOTV8 | DATE | Data do pedido gerado offline pelo servidor de faturamento - varejo | OPERACIONAL | — |
| DATA | DATE | Data do registro na tabela | OPERACIONAL | — |
| VINCULADO | VARCHAR2(1) | Armazena a informação se houve ou não vínculo entre o TV7 e o TV8 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
