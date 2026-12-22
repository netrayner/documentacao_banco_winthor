# 📊 Tabela: PCTIPOVEICULO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTIPOVEICULO | NUMBER(3,0) | Código do tipo do veículo | CHAVE PRIMÁRIA (PK) | — |
| DSCTIPOVEICULO | VARCHAR2(60) | Descrição do tipo do veículo | OPERACIONAL | — |
| CODPERFILVEICULO | NUMBER(3,0) | Código do perfil do veículo | CHAVE ESTRANGEIRA (FK) | [PCPERFILVEICULO](PCPERFILVEICULO.md) |
| TIPODIARIA | VARCHAR2(1) | Tipo de diária | OPERACIONAL | — |
| VLDIARIA | NUMBER(12,4) | Valor da diária | OPERACIONAL | — |
| TIPOTARIFAKGTRANSPORTADO | VARCHAR2(1) | Tipo deTarifa por Kg transportado | OPERACIONAL | — |
| VLTARIFAKGTRANSPORTADO | NUMBER(12,4) | Valor da Tarifa por Kg transportado | OPERACIONAL | — |
| TIPOTARIFAVOLTRANSPORTADO | VARCHAR2(1) | Tipo de Tarifa por Volume transportado | OPERACIONAL | — |
| VLTARIFAVOLTRANSPORTADO | NUMBER(12,4) | Valor da Tarifa por Volume transportado | OPERACIONAL | — |
| TIPOTARIFAQTDENTREGA | VARCHAR2(1) | Tipo de Tarifa por Qtd de Entrega | OPERACIONAL | — |
| VLTARIFAQTDENTREGA | NUMBER(12,4) | Valor de Tarifa por Qtd de Entrega | OPERACIONAL | — |
| PERIODOINIVIGENCIA | DATE | Periódo inicial de Vigência | OPERACIONAL | — |
| PERIODOFIMVIGENCIA | DATE | Periódo Final  de Vigência | OPERACIONAL | — |
| COMISSAOINCIDESOBRE | VARCHAR2(2) | Comissão incide sobre | OPERACIONAL | — |
| PONDERACAOTARIFAPESO | NUMBER(7,4) | Ponderação de tarifa sobre o peso | OPERACIONAL | — |
| PONDERACAOTARIFAVOLUME | NUMBER(7,4) | Ponderação de tarifa sobre o volume | OPERACIONAL | — |
| PONDERACAOTARIFAENTREGA | NUMBER(7,4) | Ponderação de tarifa sobre a entrega | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
