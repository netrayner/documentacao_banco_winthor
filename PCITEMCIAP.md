# 📊 Tabela: PCITEMCIAP

### Estrutura de Colunas e Restrições

    Tabela               Coluna  Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCITEMCIAP              CODPROD   NUMBER(6,0)                                 Código Produto    CHAVE PRIMÁRIA (PK)                        —
PCITEMCIAP               NUMPED  NUMBER(10,0)                               Numero do pedido    CHAVE PRIMÁRIA (PK)                        —
PCITEMCIAP               NUMSEQ   NUMBER(6,0)                                     Sequencial    CHAVE PRIMÁRIA (PK)                        —
PCITEMCIAP              PCOMPRA  NUMBER(18,6)                                Preço de compra            OPERACIONAL                        —
PCITEMCIAP             QTPEDIDA  NUMBER(20,6)                          Qtde pedida de compra            OPERACIONAL                        —
PCITEMCIAP           QTENTREGUE  NUMBER(20,6)                                  Qtde entregue            OPERACIONAL                        —
PCITEMCIAP             PERCDESC  NUMBER(12,4)               Percentual de desconto comercial            OPERACIONAL                        —
PCITEMCIAP           VLDESCONTO  NUMBER(18,6)                    Valor do desconto comercial            OPERACIONAL                        —
PCITEMCIAP            PERCDESC1  NUMBER(12,4)             Percentual de desconto comercial 1            OPERACIONAL                        —
PCITEMCIAP            PERCDESC2  NUMBER(12,4)             Percentual de desconto comercial 2            OPERACIONAL                        —
PCITEMCIAP            PERCDESC3  NUMBER(12,4)             Percentual de desconto comercial 3            OPERACIONAL                        —
PCITEMCIAP            PERCDESC4  NUMBER(12,4)             Percentual de desconto comercial 4            OPERACIONAL                        —
PCITEMCIAP            PERCDESC5  NUMBER(12,4)             Percentual de desconto comercial 5            OPERACIONAL                        —
PCITEMCIAP            PERCDESC6  NUMBER(12,4)             Percentual de desconto comercial 6            OPERACIONAL                        —
PCITEMCIAP            PERCDESC7  NUMBER(12,4)             Percentual de desconto comercial 7            OPERACIONAL                        —
PCITEMCIAP            PERCDESC8  NUMBER(12,4)             Percentual de desconto comercial 8            OPERACIONAL                        —
PCITEMCIAP            PERCDESC9  NUMBER(12,4)             Percentual de desconto comercial 9            OPERACIONAL                        —
PCITEMCIAP           PERCDESC10  NUMBER(12,4)            Percentual de desconto comercial 10            OPERACIONAL                        —
PCITEMCIAP          PERCSUFRAMA  NUMBER(12,4)                          Percentual de SUFRAMA            OPERACIONAL                        —
PCITEMCIAP            VLSUFRAMA  NUMBER(18,6)                               Valor de SUFRAMA            OPERACIONAL                        —
PCITEMCIAP             PLIQUIDO  NUMBER(18,6)                        Preço líquido de compra            OPERACIONAL                        —
PCITEMCIAP            PERCFRETE  NUMBER(12,4)                        Percentual de Frete CIF            OPERACIONAL                        —
PCITEMCIAP              VLFRETE  NUMBER(18,6)                             Valor de Frete CIF            OPERACIONAL                        —
PCITEMCIAP           PERCSEGURO  NUMBER(12,4)                              Percentual Seguro            OPERACIONAL                        —
PCITEMCIAP             VLSEGURO  NUMBER(18,6)                                Valor do Seguro            OPERACIONAL                        —
PCITEMCIAP     PERCDESPDENTRONF  NUMBER(12,4)             Percentual de despesa dentro da NF            OPERACIONAL                        —
PCITEMCIAP       VLDESPDENTRONF  NUMBER(18,6)                  Valor de despesa dentro da NF            OPERACIONAL                        —
PCITEMCIAP           VLPAUTAIPI  NUMBER(18,6)               Valor de Pauta p/ Calc.Base IPI.            OPERACIONAL                        —
PCITEMCIAP               PERIPI  NUMBER(12,4)                              Percentual de IPI            OPERACIONAL                        —
PCITEMCIAP                VLIPI  NUMBER(18,6)                                   Valor de IPI            OPERACIONAL                        —
PCITEMCIAP              PERCIVA  NUMBER(12,4)                          Índice Valor Agregado            OPERACIONAL                        —
PCITEMCIAP           REDBASEIVA  NUMBER(18,6)                    Percentual redução base IVA            OPERACIONAL                        —
PCITEMCIAP              VLPAUTA  NUMBER(18,6)                Valor de Pauta p/ Calc.Base ST.            OPERACIONAL                        —
PCITEMCIAP      VLADICIONALBCST  NUMBER(18,6)                 Valor adicional p/Calc.Base ST            OPERACIONAL                        —
PCITEMCIAP             BASEICST  NUMBER(18,6)                          Base de Calculo do ST            OPERACIONAL                        —
PCITEMCIAP          PERCALIQINT  NUMBER(12,4)            Alíquota de venda dentro UF Calc.ST            OPERACIONAL                        —
PCITEMCIAP          PERCALIQEXT  NUMBER(12,4)   Alíquota fora da UF (NF de entrada) Calc.ST)            OPERACIONAL                        —
PCITEMCIAP       REDBASEALIQEXT  NUMBER(18,6) Percentual de Redução alíquota Externa Calc.ST            OPERACIONAL                        —
PCITEMCIAP               PERCST  NUMBER(12,4)                                  Percentual ST            OPERACIONAL                        —
PCITEMCIAP                 VLST  NUMBER(18,6)                                 Valor do ST NF            OPERACIONAL                        —
PCITEMCIAP          VLPAUTAICMS  NUMBER(18,6)            Valor de Pauta p/ Calc.Base do ICMS            OPERACIONAL                        —
PCITEMCIAP             BASEICMS  NUMBER(18,6)                        Base de Calculo do ICMS            OPERACIONAL                        —
PCITEMCIAP               PERICM  NUMBER(12,4)                               Alíquota de ICMS            OPERACIONAL                        —
PCITEMCIAP           PERCICMRED  NUMBER(12,4)                       Alíquota de redução ICMS            OPERACIONAL                        —
PCITEMCIAP               VLICMS  NUMBER(18,6)                                  Valor do ICMS            OPERACIONAL                        —
PCITEMCIAP          PERCREDICMS  NUMBER(12,4)                Alíquota de ICMS p/ Calc.Custo.            OPERACIONAL                        —
PCITEMCIAP           VLCREDICMS  NUMBER(18,6)                    Valor do ICMS p/ Calc.Custo            OPERACIONAL                        —
PCITEMCIAP PERCCREDICMPRESUMIDO  NUMBER(12,4)                     Alíquota de ICMS Presumido            OPERACIONAL                        —
PCITEMCIAP      VLCREDPRESUMIDO  NUMBER(18,6)                        Valor do ICMS presumido            OPERACIONAL                        —
PCITEMCIAP      VLBASEPISCOFINS  NUMBER(18,6)            Valor da Base de calculo PIS/COFINS            OPERACIONAL                        —
PCITEMCIAP               PERPIS  NUMBER(12,4)                                Alíquota de PIS            OPERACIONAL                        —
PCITEMCIAP            VLCREDPIS  NUMBER(18,6)                        Valor do crédito de PIS            OPERACIONAL                        —
PCITEMCIAP            PERCOFINS  NUMBER(12,4)                             Alíquota de COFINS            OPERACIONAL                        —
PCITEMCIAP         VLCREDCOFINS  NUMBER(18,6)                     Valor de crédito de COFINS            OPERACIONAL                        —
PCITEMCIAP                  OBS VARCHAR2(500)                            Observação do item.            OPERACIONAL                        —
PCITEMCIAP  CODSITTRIBPISCOFINS   NUMBER(3,0)          Código Situação tributaria PIS/COFINS            OPERACIONAL                        —
PCITEMCIAP     VLPAUTAPISCOFINS  NUMBER(18,6)                               Pauta Pis/Cofins            OPERACIONAL                        —
PCITEMCIAP    APLICPERCIVAPAUTA   VARCHAR2(1)              Aplica IVA sobre o valor de Pauta            OPERACIONAL                        —
PCITEMCIAP  APLICREDBASEIVAPLIQ   VARCHAR2(1)           Aplica Redução Base s/ Preço Líquido            OPERACIONAL                        —
PCITEMCIAP      PISCOFINSRETIDO   VARCHAR2(1)                              Pis/Cofins Retido            OPERACIONAL                        —
PCITEMCIAP     BASEDIFALIQUOTAS  NUMBER(18,6)        Base de calculo diferencial de aliquota            OPERACIONAL                        —
PCITEMCIAP     PERCDIFALIQUOTAS  NUMBER(12,4)          Percentual do diferencial de aliquota            OPERACIONAL                        —
PCITEMCIAP       VLDIFALIQUOTAS  NUMBER(18,6)               Valor do diferencial de aliquota            OPERACIONAL                        —
PCITEMCIAP      PERCALIQINTICMS  NUMBER(12,4)           Percentual de alíquota interna ICMS             OPERACIONAL                        —
PCITEMCIAP      PERCALIQEXTICMS  NUMBER(12,4)            Percentual de alíquota externa ICMS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*