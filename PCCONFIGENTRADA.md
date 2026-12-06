# 📊 Tabela: PCCONFIGENTRADA

### Estrutura de Colunas e Restrições

         Tabela                   Coluna Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFIGENTRADA        USAACRESCIMOCUSTO  VARCHAR2(1)                         Usa acréscimo custo            OPERACIONAL                        —
PCCONFIGENTRADA     USADESCONTOCOMERCIAL  VARCHAR2(1)                      Usa desconto comercial            OPERACIONAL                        —
PCCONFIGENTRADA    USADESCONTOFINANCEIRO  VARCHAR2(1)                     Usa Desconto financeiro            OPERACIONAL                        —
PCCONFIGENTRADA USADESCONTOPRODUTORRURAL  VARCHAR2(1)                 Usa desconto produtor rural            OPERACIONAL                        —
PCCONFIGENTRADA     USADESPESAFINANCEIRA  VARCHAR2(1)                     Usa despesas financeira            OPERACIONAL                        —
PCCONFIGENTRADA   USADIFERENCIALALIQUOTA  VARCHAR2(1)                 Usa diferencial de alíquota            OPERACIONAL                        —
PCCONFIGENTRADA              USAFRETECIF  VARCHAR2(1)                               Usa Frete CIF            OPERACIONAL                        —
PCCONFIGENTRADA              USAFRETEFOB  VARCHAR2(1)                               Usa Frete FOB            OPERACIONAL                        —
PCCONFIGENTRADA                  USAICMS  VARCHAR2(1)                                    Usa ICMS            OPERACIONAL                        —
PCCONFIGENTRADA        USAICMSANTECIPADO  VARCHAR2(1)                         Usa ICMS antecipado            OPERACIONAL                        —
PCCONFIGENTRADA         USAICMSPRESUMIDO  VARCHAR2(1)                  Usa ICMS crédito presumido            OPERACIONAL                        —
PCCONFIGENTRADA                   USAIPI  VARCHAR2(1)                                     Usa IPI            OPERACIONAL                        —
PCCONFIGENTRADA     USAOUTRASDESPESAGUIA  VARCHAR2(1)     Usa outras despesas - fora da NF / Guia            OPERACIONAL                        —
PCCONFIGENTRADA       USAOUTRASDESPESANF  VARCHAR2(1)          Usa outras despesas - dentro da NF            OPERACIONAL                        —
PCCONFIGENTRADA             USAPISCOFINS  VARCHAR2(1)                              Usa PIS/COFINS            OPERACIONAL                        —
PCCONFIGENTRADA      USAPRAZOENTREGAITEM  VARCHAR2(1)               Usa prazo de entrega por item            OPERACIONAL                        —
PCCONFIGENTRADA                USASEGURO  VARCHAR2(1)                                  Usa seguro            OPERACIONAL                        —
PCCONFIGENTRADA                USASTGUIA  VARCHAR2(1)                  Usa ST - fora da NF / Guia            OPERACIONAL                        —
PCCONFIGENTRADA                  USASTNF  VARCHAR2(1)                       Usa ST - dentro da NF            OPERACIONAL                        —
PCCONFIGENTRADA               USASUFRAMA  VARCHAR2(1)                                 Usa SUFRAMA            OPERACIONAL                        —
PCCONFIGENTRADA         USAVERBADINHEIRO  VARCHAR2(1)                        Usa verba - dinheiro            OPERACIONAL                        —
PCCONFIGENTRADA       USAVERBAMERCADORIA  VARCHAR2(1)                      Usa verba - mercadoria            OPERACIONAL                        —
PCCONFIGENTRADA           USAVERBAOUTRAS  VARCHAR2(1)                          Usa verba - outras            OPERACIONAL                        —
PCCONFIGENTRADA            USAIMPORTACAO  VARCHAR2(1) Usa tributação de importação de mercadoria.            OPERACIONAL                        —
PCCONFIGENTRADA            USACONSIGNADO  VARCHAR2(1)         Usa compra de produtos consignados.            OPERACIONAL                        —
PCCONFIGENTRADA           USAMEDICAMENTO  VARCHAR2(1) Usa tributação de importação de mercadoria.            OPERACIONAL                        —
PCCONFIGENTRADA      USAMOEDAESTRANGEIRA  VARCHAR2(1)         Usa compra de produtos consignados.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*