# 📊 Tabela: PCPEDIFVMANIF

### Estrutura de Colunas e Restrições

       Tabela             Coluna   Tipo/Tamanho                                                                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDIFVMANIF          NUMPEDRCA   NUMBER(10,0)                                                                                                         Número do pedido.            OPERACIONAL                        —
PCPEDIFVMANIF            CODPROD    NUMBER(6,0)                                                                                                        Código do produto.            OPERACIONAL                        —
PCPEDIFVMANIF                 QT   NUMBER(14,4)                                                                                                       Quantidade vendida.            OPERACIONAL                        —
PCPEDIFVMANIF             PVENDA   NUMBER(18,6)                                                                                                           Preço de venda.            OPERACIONAL                        —
PCPEDIFVMANIF         BASECALCST   NUMBER(18,6)                                                                                                       Base de calculo ST.            OPERACIONAL                        —
PCPEDIFVMANIF                 ST   NUMBER(18,6)                                                                                                              Valor da ST.            OPERACIONAL                        —
PCPEDIFVMANIF            PERCICM   NUMBER(12,4)                                                                                                                   % ICMS.            OPERACIONAL                        —
PCPEDIFVMANIF        PERCBASERED   NUMBER(12,4)                                                                                                   % de redução base ICMS.            OPERACIONAL                        —
PCPEDIFVMANIF           BASEICMS   NUMBER(12,4)                                                                                                  Base de calculo de ICMS.            OPERACIONAL                        —
PCPEDIFVMANIF          CANCELADO    VARCHAR2(1)                                                                                                       "S" para cancelado.            OPERACIONAL                        —
PCPEDIFVMANIF      OBSERVACAO_PC VARCHAR2(4000) Observações do processamento. Este campo será alimentado pela PC Sistemas com críticas sobre a importação deste registro.            OPERACIONAL                        —
PCPEDIFVMANIF        DTALTERACAO           DATE                                                                                             Data de Alteração no registro            OPERACIONAL                        —
PCPEDIFVMANIF         DTINCLUSAO           DATE                                                                                              Data de Inclusão no registro            OPERACIONAL                        —
PCPEDIFVMANIF        CODAUXILIAR   NUMBER(20,0)                                                                                               Codigo de barras do produto            OPERACIONAL                        —
PCPEDIFVMANIF            PERCIPI   NUMBER(12,4)                                                                                                         Percentual de IPI            OPERACIONAL                        —
PCPEDIFVMANIF              VLIPI   NUMBER(18,6)                                                                                                              Valor de IPI            OPERACIONAL                        —
PCPEDIFVMANIF           SUGESTAO    VARCHAR2(1)                                                                                   Informa se o item foi sugestão de venda            OPERACIONAL                        —
PCPEDIFVMANIF           CODCOMBO   NUMBER(10,0)                                                                                                           Código do Combo            OPERACIONAL                        —
PCPEDIFVMANIF  DTABERTURAPEDPALM           DATE                                                                                               Data de abertura do pedido.            OPERACIONAL                        —
PCPEDIFVMANIF             CGCENT   VARCHAR2(18)                                                                                                           CGC do Cliente.            OPERACIONAL                        —
PCPEDIFVMANIF            CODUSUR    NUMBER(4,0)                                                                                                            Código do RCA.            OPERACIONAL                        —
PCPEDIFVMANIF       CODPRODTROCA    NUMBER(6,0)                                                                     Código do produto que está sendo entregue ao cliente.            OPERACIONAL                        —
PCPEDIFVMANIF            QTTROCA   NUMBER(20,6)                                                                                             Quantidade de itens trocados.            OPERACIONAL                        —
PCPEDIFVMANIF          DTVALPROD           DATE                                                                     Data de validade do produto que está sendo recolhido.            OPERACIONAL                        —
PCPEDIFVMANIF     DTVALPRODTROCA           DATE                                                                                Data de validade do novo produto entregue.            OPERACIONAL                        —
PCPEDIFVMANIF         CODINDENIZ   NUMBER(10,0)                                                                                Código da indenizacao gravada na PCINDCFV.            OPERACIONAL                        —
PCPEDIFVMANIF             AVARIA    VARCHAR2(1)                                                           Indica se item está avariado, utilizado pelo processo de troca.            OPERACIONAL                        —
PCPEDIFVMANIF   CODAUXILIARTROCA   NUMBER(20,0)                                                                              Codigo de barras do produto a ser recolhido.            OPERACIONAL                        —
PCPEDIFVMANIF           VLOUTROS   NUMBER(18,6)                                                                                                  Valor de outras despesas            OPERACIONAL                        —
PCPEDIFVMANIF          TIPOCOMBO    VARCHAR2(1)                                                    Identifica se o compo 'A - Ativando campanha ' ou 'C - Combo Contínuo'            OPERACIONAL                        —
PCPEDIFVMANIF      VLBASEFCPICMS   NUMBER(18,6)                                                                    Valor da base de calculo do Fundo de Combate a Pobreza            OPERACIONAL                        —
PCPEDIFVMANIF        VLBASEFCPST   NUMBER(18,6)                                                                 Valor de base de calculo do Fundo de Combate a Pobreza ST            OPERACIONAL                        —
PCPEDIFVMANIF       VLBCFCPSTRET   NUMBER(18,6)                                                               Valor da base de calculo do FCP retido anteriormente por ST            OPERACIONAL                        —
PCPEDIFVMANIF        PERFCPSTRET   NUMBER(12,4)                                                        Percentual do FCP retido anteriormente por Substituição Tributaria            OPERACIONAL                        —
PCPEDIFVMANIF         VLFCPSTRET   NUMBER(18,6)                                                                           Valor do FCP retido por Substituição Tributária            OPERACIONAL                        —
PCPEDIFVMANIF           PERFCPSN   NUMBER(12,4)                                                                Aliquota aplicável de cálculo do crédito(SIMPLES NACIONAL)            OPERACIONAL                        —
PCPEDIFVMANIF    VLCREDFCPICMSSN   NUMBER(18,6)                         Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (SIMPLES NACIONAL)            OPERACIONAL                        —
PCPEDIFVMANIF             VLFECP   NUMBER(18,6)                                                                                                               Valor Fecp.            OPERACIONAL                        —
PCPEDIFVMANIF  VLACRESCIMOFUNCEP   NUMBER(18,6)                                                                                                    Valor Acrescimo FUNCEP            OPERACIONAL                        —
PCPEDIFVMANIF PERACRESCIMOFUNCEP   NUMBER(12,4)                                                                                               Percentual Acrescimo FUNCEP            OPERACIONAL                        —
PCPEDIFVMANIF       ALIQICMSFECP   NUMBER(12,4)                                                                                                    Alíquota de ICMS Fecp.            OPERACIONAL                        —
PCPEDIFVMANIF            BONIFIC    VARCHAR2(1)                                                                                      Indica se o item é bonificado ou não            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*