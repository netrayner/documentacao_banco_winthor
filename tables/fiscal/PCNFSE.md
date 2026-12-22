# 📊 Tabela: PCNFSE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| TIPOMOV | VARCHAR2(1) | Tipo da movimentação | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSACAO | NUMBER(10,0) | Número da transação | CHAVE PRIMÁRIA (PK) | — |
| DATA_HORA_EMISSAO | TIMESTAMP(0) | Data e hora da emissão da DPS | OPERACIONAL | — |
| DATA_COMPETENCIA | DATE | Data da competência | OPERACIONAL | — |
| COD_MUN_EMISSOR | NUMBER(7,0) | Código IBGE do município emissor | OPERACIONAL | — |
| NOME_MUN_EMISSOR | VARCHAR2(100) | Nome do município emissor | OPERACIONAL | — |
| COD_TRIB_NAC | VARCHAR2(6) | Código de tributação nacionanl | OPERACIONAL | — |
| DESC_TRIB_NAC | VARCHAR2(600) | Descrição da tributação nacional | OPERACIONAL | — |
| COD_TRIB_MUN | VARCHAR2(20) | Código da tributação municipal | OPERACIONAL | — |
| DESC_TRIB_MUN | VARCHAR2(600) | Descrição da tributação municipal | OPERACIONAL | — |
| DESC_NBS | VARCHAR2(600) | Descrição da NBS (Nomenclatura Brasileira de Serviços) | OPERACIONAL | — |
| DESC_SERVICO | VARCHAR2(1000) | Descrição do serviço prestado | OPERACIONAL | — |
| V_BC_ISS | NUMBER(15,2) | Base de cálculo do ISSQN | OPERACIONAL | — |
| ALIQ_ISS | NUMBER(15,2) | Alíquota do ISS aplicada | OPERACIONAL | — |
| V_ISS_RETIDO | NUMBER(15,2) | Valor do ISS retido | OPERACIONAL | — |
| V_BC_PISCOFINS | NUMBER(15,2) | Valor da base de cálculo para PIS e COFINS | OPERACIONAL | — |
| V_PIS | NUMBER(15,2) | Valor do PIS | OPERACIONAL | — |
| V_COFINS | NUMBER(15,2) | Valor do COFINS | OPERACIONAL | — |
| V_IRRF | NUMBER(15,2) | Valor do imposto de renda retido | OPERACIONAL | — |
| V_CSLL | NUMBER(15,2) | Valor da CSLL retida | OPERACIONAL | — |
| V_IBS_UF | NUMBER(15,2) | Valor do IBS destinado ao estado | OPERACIONAL | — |
| V_IBS_MUN | NUMBER(15,2) | Valor do IBS destinado ao município | OPERACIONAL | — |
| V_CBS | NUMBER(15,2) | Valor da CBS | OPERACIONAL | — |
| CST_IBS_CBS | VARCHAR2(3) | Código da situação tributária IBS/CBS | OPERACIONAL | — |
| V_SERVICO | NUMBER(15,2) | Valor bruto do serviço | OPERACIONAL | — |
| V_TOTAL_RET | NUMBER(15,2) | Valor total das retenções federais | OPERACIONAL | — |
| V_LIQUIDO | NUMBER(15,2) | Valor final a ser pago ao prestador | OPERACIONAL | — |
| ALIQ_CBS | NUMBER(15,2) | Alíquota do CBS | OPERACIONAL | — |
| ALIQ_IBS_UF | NUMBER(15,2) | Alíquota do IBS destinado ao estado | OPERACIONAL | — |
| ALIQ_IBS_MUN | NUMBER(15,2) | Alíquota do IBS destinado ao município | OPERACIONAL | — |
| ALIQ_PIS | NUMBER(15,2) | Alíquota do PIS | OPERACIONAL | — |
| ALIQ_COFINS | NUMBER(15,2) | Alíquota do COFINS | OPERACIONAL | — |
| V_TRIB_FED | NUMBER(15,2) | Valor aproximado dos tributos federais | OPERACIONAL | — |
| V_TRIB_EST | NUMBER(15,2) | Valor aproximado dos tributos estaduais | OPERACIONAL | — |
| V_TRIB_MUN | NUMBER(15,2) | Valor aproximado dos tributos municipais | OPERACIONAL | — |
| TIPO_RETENCAO_ISSQN | NUMBER(3,0) | Tipo de retenção do ISSQN | OPERACIONAL | — |
| TRIBUTACAO_ISSQN | NUMBER(3,0) | Tipo de Tributação do ISSQN | OPERACIONAL | — |
| CODMUNIBGE | NUMBER(10,0) | Código municipal do IBGE | OPERACIONAL | — |
| V_BC_IBS_CBS | NUMBER(15,2) | Valor da base de cálculo do IBS/CBS | OPERACIONAL | — |
| CCLASSTRIB | VARCHAR2(6) | Código de Classificação Tributária | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
