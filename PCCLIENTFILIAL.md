# 📊 Tabela: PCCLIENTFILIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Indica o código do cliente. | CHAVE PRIMÁRIA (PK) | — |
| PERCOMCLI | NUMBER(6,2) | Indica o percentual de comissão RCA. | OPERACIONAL | — |
| PERCOMMOT | NUMBER(6,2) | Indica o percentual de comissão motorista. | OPERACIONAL | — |
| PERCOMFILIALBROKER | NUMBER(6,2) | Indica a comissão da Filial paga pela indústria por cliente e filial. | OPERACIONAL | — |
| PERCOMTERCBROKER | NUMBER(6,2) | Indica a comissão de terceiros pago pela indústria por cliente e filial. | OPERACIONAL | — |
| PERFRETEBROKER | NUMBER(6,2) | Indica a comissão de terceiros pago pela indústria por cliente e filial. | OPERACIONAL | — |
| PERCSEGURO | NUMBER(18,6) | Percentual de Seguro | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Valor do Seguro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
