# 📊 Tabela: PCCOMRCA

### Estrutura de Colunas e Restrições

  Tabela                   Coluna Tipo/Tamanho                                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMRCA                CODFILIAL  VARCHAR2(2)                                                                                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOMRCA               DATAINICIO         DATE                                                                                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOMRCA                  DATAFIM         DATE                                                                                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOMRCA            CODSUPERVISOR  NUMBER(4,0)                                                                                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOMRCA                  CODUSUR  NUMBER(4,0)                                                                                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOMRCA                     QTNF  NUMBER(6,0)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA                  VLVENDA NUMBER(12,2)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA                   PERCOM  NUMBER(7,4)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA               VLCOMISSAO NUMBER(12,2)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA              VLDEVOLUCAO NUMBER(12,2)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA           VLESTORNODEVOL NUMBER(12,2)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA                   VLVALE NUMBER(12,2)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA                  VLVALOR NUMBER(12,2)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA                PERPAGCOM  NUMBER(5,2)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA                  DTFECHA         DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA                     TIPO  VARCHAR2(1)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA                 NUMTRANS  NUMBER(8,0)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA                PERCOMPAG  NUMBER(5,2)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA             CODFUNCFECHA  NUMBER(8,0)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA               CODFUNCALT  NUMBER(8,0)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA               PERCOMORIG  NUMBER(5,2)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA              VLCOMISORIG NUMBER(12,2)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA                CODROTINA  NUMBER(6,0)                                                           Indica o código da rotina que a comissão foi gerada.            OPERACIONAL                        —
PCCOMRCA              TIPOPERIODO VARCHAR2(20)                                         Indica o tipo de período informado na 1266: Faturamento ou Fechamento.            OPERACIONAL                        —
PCCOMRCA         TIPOPREPCOMISSAO  VARCHAR2(1)                                                                Tipo de comissao L - liquidez   F - faturamento            OPERACIONAL                        —
PCCOMRCA                VALORINSS NUMBER(12,2)                                                                        Valor do imposto INSS sobre a comissão.            OPERACIONAL                        —
PCCOMRCA                VALORIRRF NUMBER(12,2)                                                                    Valor do imposto de renda sobre a comissão.            OPERACIONAL                        —
PCCOMRCA         VALORTOTIMPOSTOS NUMBER(12,2)                                                         Soma dos impostos para o cálculo de comissão de venda.            OPERACIONAL                        —
PCCOMRCA                 VALORISS NUMBER(12,2)                                                                         Valor do imposto ISS sobre a comissão.            OPERACIONAL                        —
PCCOMRCA                VALORCSRF NUMBER(12,2)                                                                                Valor do CSRF sobre a comissão.            OPERACIONAL                        —
PCCOMRCA                 VALORPIS NUMBER(12,2)                                                                                 Valor do PIS sobre a comissão.            OPERACIONAL                        —
PCCOMRCA              VALORCOFINS NUMBER(12,2)                                                                              Valor do COFINS sobre a comissão.            OPERACIONAL                        —
PCCOMRCA      VLVALECONSIDERADOBC NUMBER(12,2)                                                     Valor de vales considerados na base de cálculo do imposto.            OPERACIONAL                        —
PCCOMRCA        TIPOVALORCOMISSAO  VARCHAR2(3)                  Este campo corresponde ao tipo de valor recebido ultilizado no cálculo para gerar a comissão.            OPERACIONAL                        —
PCCOMRCA          RECNUM_PCCORREN  NUMBER(8,0)                              Campo corresponde ao número do vale lançado ao realizar o fechamento da comissão.            OPERACIONAL                        —
PCCOMRCA            RECNUM_PCLANC  NUMBER(8,0)                    Campo corresponde ao número do contas a pagar lançado ao realizar o fechamento da comissão.            OPERACIONAL                        —
PCCOMRCA   RECNUM_PCCORREN_ADIANT  NUMBER(8,0)                                                              Este campo corresponde ao número do vale lançado.            OPERACIONAL                        —
PCCOMRCA        COMISSAOEXPORTADA  VARCHAR2(1)                                                                                            Comissão exportada.            OPERACIONAL                        —
PCCOMRCA             CONTROLADORM  VARCHAR2(1)                                                                                            Controlado pelo RM.            OPERACIONAL                        —
PCCOMRCA        CODCONTAGERENCIAL NUMBER(10,0)                                                                                     Código da conta gerencial.            OPERACIONAL                        —
PCCOMRCA       DTCOMPETENCIAFOLHA         DATE                                                                                        Data competência folha.            OPERACIONAL                        —
PCCOMRCA      PERCCOMISSAORATEADA  NUMBER(5,2)                                          Campo corresponde ao percentual da comissão rateada por RCA/Operador.            OPERACIONAL                        —
PCCOMRCA      TIPOCOMISSAORATEADA  NUMBER(1,0) Campo corresponde a qual percentual de rateio foi considerado, o informado na tela ou o cadastrado para o RCA.            OPERACIONAL                        —
PCCOMRCA  TIPOFUNCCOMISSAORATEADA  VARCHAR2(2)                           Campo corresponde a qual tipo de funcionario a comissão corresponde RCA ou Operador.    CHAVE PRIMÁRIA (PK)                        —
PCCOMRCA CRITERIOCOMISSAOLIQUIDEZ VARCHAR2(10)                                                                  Critério de apuração da comissão por liquidez            OPERACIONAL                        —
PCCOMRCA         COMISSAOAGRUPADA  VARCHAR2(1)                                                                    Identifica se é para usar comissão agrupada            OPERACIONAL                        —
PCCOMRCA      CODCOMISSAOAGRUPADA  NUMBER(8,0)                                                                                        Id da comissão agrupada            OPERACIONAL                        —
PCCOMRCA               VLFATORCOM NUMBER(12,2)                                                                                     Valor do fator de comissão            OPERACIONAL                        —
PCCOMRCA             CODIGOCOMRCA NUMBER(14,0)                                                          Campo para identificar os vales que compõe a comissão            OPERACIONAL                        —
PCCOMRCA             TIPOCOMISSAO  VARCHAR2(1)                                                                         Tipo de comissão (Produto, RCA, Outro)            OPERACIONAL                        —
PCCOMRCA                   NUMSEQ NUMBER(18,0)                                                                                              Número Sequencial            OPERACIONAL                        —
PCCOMRCA                  DIASDSR  NUMBER(3,0)                                                                            Dias de descanso semanal remunerado            OPERACIONAL                        —
PCCOMRCA                 VALORDSR NUMBER(12,2)                                                                           Valor do descanso semanal remunerado            OPERACIONAL                        —
PCCOMRCA          DATAINICIOVALES         DATE                                                                                       DATA DO PERIODO DE VALES            OPERACIONAL                        —
PCCOMRCA             DATAFIMVALES         DATE                                                                                   DATA FIM DO PERIODO DE VALES            OPERACIONAL                        —
PCCOMRCA            DEDUZVLOUTRAS  VARCHAR2(1)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA               DEDUZFRETE  VARCHAR2(1)                                                                                                            Sem descrição            OPERACIONAL                        —
PCCOMRCA            ABATERVALERCA  VARCHAR2(1)                                              Campo para definir se irá incluir os vales para fechamento do Rca            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*