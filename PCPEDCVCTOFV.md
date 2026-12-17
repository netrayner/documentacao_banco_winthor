# 📊 Tabela: PCPEDCVCTOFV

> **Descrição (Oracle):** Tabela que irá receber datas de vencimento de pedidos com plano de pagamento com forma de parcelamento variável

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDRCA | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CGCCLI | VARCHAR2(18) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DTABERTURAPEDPALM | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMPARCELA | NUMBER(10,0) | Número da parcela | CHAVE PRIMÁRIA (PK) | — |
| DTVENC | DATE | Data de vencimento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
