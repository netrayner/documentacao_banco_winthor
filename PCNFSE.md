# 📊 Tabela: PCNFSE

### Estrutura de Colunas e Restrições

Tabela              Coluna   Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFSE           CODFILIAL    VARCHAR2(2)                                       Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCNFSE             TIPOMOV    VARCHAR2(1)                                   Tipo da movimentação    CHAVE PRIMÁRIA (PK)                        —
PCNFSE        NUMTRANSACAO   NUMBER(10,0)                                    Número da transação    CHAVE PRIMÁRIA (PK)                        —
PCNFSE   DATA_HORA_EMISSAO   TIMESTAMP(0)                          Data e hora da emissão da DPS            OPERACIONAL                        —
PCNFSE    DATA_COMPETENCIA           DATE                                    Data da competência            OPERACIONAL                        —
PCNFSE     COD_MUN_EMISSOR    NUMBER(7,0)                       Código IBGE do município emissor            OPERACIONAL                        —
PCNFSE    NOME_MUN_EMISSOR  VARCHAR2(100)                              Nome do município emissor            OPERACIONAL                        —
PCNFSE        COD_TRIB_NAC    VARCHAR2(6)                         Código de tributação nacionanl            OPERACIONAL                        —
PCNFSE       DESC_TRIB_NAC  VARCHAR2(600)                       Descrição da tributação nacional            OPERACIONAL                        —
PCNFSE        COD_TRIB_MUN   VARCHAR2(20)                         Código da tributação municipal            OPERACIONAL                        —
PCNFSE       DESC_TRIB_MUN  VARCHAR2(600)                      Descrição da tributação municipal            OPERACIONAL                        —
PCNFSE            DESC_NBS  VARCHAR2(600) Descrição da NBS (Nomenclatura Brasileira de Serviços)            OPERACIONAL                        —
PCNFSE        DESC_SERVICO VARCHAR2(1000)                          Descrição do serviço prestado            OPERACIONAL                        —
PCNFSE            V_BC_ISS   NUMBER(15,2)                               Base de cálculo do ISSQN            OPERACIONAL                        —
PCNFSE            ALIQ_ISS   NUMBER(15,2)                               Alíquota do ISS aplicada            OPERACIONAL                        —
PCNFSE        V_ISS_RETIDO   NUMBER(15,2)                                    Valor do ISS retido            OPERACIONAL                        —
PCNFSE      V_BC_PISCOFINS   NUMBER(15,2)             Valor da base de cálculo para PIS e COFINS            OPERACIONAL                        —
PCNFSE               V_PIS   NUMBER(15,2)                                           Valor do PIS            OPERACIONAL                        —
PCNFSE            V_COFINS   NUMBER(15,2)                                        Valor do COFINS            OPERACIONAL                        —
PCNFSE              V_IRRF   NUMBER(15,2)                       Valor do imposto de renda retido            OPERACIONAL                        —
PCNFSE              V_CSLL   NUMBER(15,2)                                   Valor da CSLL retida            OPERACIONAL                        —
PCNFSE            V_IBS_UF   NUMBER(15,2)                       Valor do IBS destinado ao estado            OPERACIONAL                        —
PCNFSE           V_IBS_MUN   NUMBER(15,2)                    Valor do IBS destinado ao município            OPERACIONAL                        —
PCNFSE               V_CBS   NUMBER(15,2)                                           Valor da CBS            OPERACIONAL                        —
PCNFSE         CST_IBS_CBS    VARCHAR2(3)                  Código da situação tributária IBS/CBS            OPERACIONAL                        —
PCNFSE           V_SERVICO   NUMBER(15,2)                                 Valor bruto do serviço            OPERACIONAL                        —
PCNFSE         V_TOTAL_RET   NUMBER(15,2)                     Valor total das retenções federais            OPERACIONAL                        —
PCNFSE           V_LIQUIDO   NUMBER(15,2)                    Valor final a ser pago ao prestador            OPERACIONAL                        —
PCNFSE            ALIQ_CBS   NUMBER(15,2)                                        Alíquota do CBS            OPERACIONAL                        —
PCNFSE         ALIQ_IBS_UF   NUMBER(15,2)                    Alíquota do IBS destinado ao estado            OPERACIONAL                        —
PCNFSE        ALIQ_IBS_MUN   NUMBER(15,2)                 Alíquota do IBS destinado ao município            OPERACIONAL                        —
PCNFSE            ALIQ_PIS   NUMBER(15,2)                                        Alíquota do PIS            OPERACIONAL                        —
PCNFSE         ALIQ_COFINS   NUMBER(15,2)                                     Alíquota do COFINS            OPERACIONAL                        —
PCNFSE          V_TRIB_FED   NUMBER(15,2)                 Valor aproximado dos tributos federais            OPERACIONAL                        —
PCNFSE          V_TRIB_EST   NUMBER(15,2)                Valor aproximado dos tributos estaduais            OPERACIONAL                        —
PCNFSE          V_TRIB_MUN   NUMBER(15,2)               Valor aproximado dos tributos municipais            OPERACIONAL                        —
PCNFSE TIPO_RETENCAO_ISSQN    NUMBER(3,0)                              Tipo de retenção do ISSQN            OPERACIONAL                        —
PCNFSE    TRIBUTACAO_ISSQN    NUMBER(3,0)                            Tipo de Tributação do ISSQN            OPERACIONAL                        —
PCNFSE          CODMUNIBGE   NUMBER(10,0)                               Código municipal do IBGE            OPERACIONAL                        —
PCNFSE        V_BC_IBS_CBS   NUMBER(15,2)                    Valor da base de cálculo do IBS/CBS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*