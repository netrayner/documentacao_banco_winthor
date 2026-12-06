# 📊 Tabela: PCTEMP_PISCOFINS

### Estrutura de Colunas e Restrições

          Tabela                   Coluna  Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTEMP_PISCOFINS                  TIPOMOV       CHAR(1)                                      Tipo Movimentação            OPERACIONAL                        —
PCTEMP_PISCOFINS              NAT_BC_CRED   VARCHAR2(2)                               Natureza Base do Crédito            OPERACIONAL                        —
PCTEMP_PISCOFINS                  CODPROD  VARCHAR2(60)                                         Código Produto            OPERACIONAL                        —
PCTEMP_PISCOFINS                  CST_PIS   NUMBER(3,0)                         Código Situação Tributária PIS            OPERACIONAL                        —
PCTEMP_PISCOFINS               CST_COFINS   NUMBER(3,0)                      Código Situação Tributária COFINS            OPERACIONAL                        —
PCTEMP_PISCOFINS                   VLOPER  NUMBER(18,2)                                         Valor Operação            OPERACIONAL                        —
PCTEMP_PISCOFINS          VLBASEPISCOFINS  NUMBER(18,2)                                  Valor Base PIS/COFINS            OPERACIONAL                        —
PCTEMP_PISCOFINS                   PERPIS  NUMBER(10,4)                                         Percentual PIS            OPERACIONAL                        —
PCTEMP_PISCOFINS                    VLPIS  NUMBER(18,2)                                              Valor PIS            OPERACIONAL                        —
PCTEMP_PISCOFINS                PERCOFINS  NUMBER(10,4)                                      Percentual COFINS            OPERACIONAL                        —
PCTEMP_PISCOFINS                 VLCOFINS  NUMBER(18,2)                                          Valor CO}FINS            OPERACIONAL                        —
PCTEMP_PISCOFINS                 REGISTRO   VARCHAR2(4)                                               Registro            OPERACIONAL                        —
PCTEMP_PISCOFINS                   MODELO   VARCHAR2(2)                                                 Modelo            OPERACIONAL                        —
PCTEMP_PISCOFINS                  CODCONT   NUMBER(2,0)                                        Código Contábil            OPERACIONAL                        —
PCTEMP_PISCOFINS                CODFISCAL   NUMBER(4,0)                                          Código Fiscal            OPERACIONAL                        —
PCTEMP_PISCOFINS                  CODCRED   NUMBER(3,0)                                         Código Crédito            OPERACIONAL                        —
PCTEMP_PISCOFINS                      NCM  VARCHAR2(15)                                                    NCM            OPERACIONAL                        —
PCTEMP_PISCOFINS                  NAT_REC  NUMBER(10,0)                                  Natureza Recolhimento            OPERACIONAL                        —
PCTEMP_PISCOFINS                    IDREG   NUMBER(2,0)                                            ID Registro            OPERACIONAL                        —
PCTEMP_PISCOFINS           BASE_QUANT_PIS  NUMBER(18,3)                                    Base Quantidade PIS            OPERACIONAL                        —
PCTEMP_PISCOFINS             PERPIS_REAIS  NUMBER(18,4)                                   Percentual PIS Reais            OPERACIONAL                        —
PCTEMP_PISCOFINS        BASE_QUANT_COFINS  NUMBER(18,3)                                 Base Quantidade COFINS            OPERACIONAL                        —
PCTEMP_PISCOFINS          PERCOFINS_REAIS  NUMBER(18,4)                                Percentual COFINS Reais            OPERACIONAL                        —
PCTEMP_PISCOFINS                  COD_CTA  VARCHAR2(60)                                           Código Conta            OPERACIONAL                        —
PCTEMP_PISCOFINS               DESC_COMPL VARCHAR2(200)                                 Descrição Complementar            OPERACIONAL                        —
PCTEMP_PISCOFINS                  CODCEST   VARCHAR2(7)                                                    Sem descrição            OPERACIONAL                        —
PCTEMP_PISCOFINS         CODCONTACONTSPED VARCHAR2(255)        Código de Contas Contábeis para geração do SPED            OPERACIONAL                        —
PCTEMP_PISCOFINS DEDUZIRICMSBASEPISCOFINS   VARCHAR2(1) Deduzir Valor do ICMS na Base de Cálculo do PIS/COFINS            OPERACIONAL                        —
PCTEMP_PISCOFINS                   VLICMS  NUMBER(22,6)                                          Valor do ICMS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*