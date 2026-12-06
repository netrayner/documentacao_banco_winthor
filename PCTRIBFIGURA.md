# 📊 Tabela: PCTRIBFIGURA

### Estrutura de Colunas e Restrições

      Tabela                        Coluna  Tipo/Tamanho                                                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTRIBFIGURA                     CODFIGURA   NUMBER(8,0)                                                                           Código figura tributária.    CHAVE PRIMÁRIA (PK)                        —
PCTRIBFIGURA                     DESCRICAO VARCHAR2(100)                                                                                Descrição da figura.            OPERACIONAL                        —
PCTRIBFIGURA          PERCCREDICMPRESUMIDO   NUMBER(8,4)                                                                               %Créd.ICMS Presumido.            OPERACIONAL                        —
PCTRIBFIGURA               VLCREDPRESUMIDO  NUMBER(18,6)                                                                           Vlr.Créd. ICMS Presumido.            OPERACIONAL                        —
PCTRIBFIGURA              VLICMSANTECIPADO  NUMBER(18,6)                                                                                Vlr.ICMS Antecipado.            OPERACIONAL                        —
PCTRIBFIGURA             PERICMSANTECIPADO  NUMBER(12,4)                                                                                   %ICMS Antecipado.            OPERACIONAL                        —
PCTRIBFIGURA              VLPAUTAICMSANTEC  NUMBER(18,6)                                                                         Vlr. Pauta ICMS Antecipado.            OPERACIONAL                        —
PCTRIBFIGURA                   CALCCREDIPI   VARCHAR2(1)                                                                             Calcula crédito de IPI.            OPERACIONAL                        —
PCTRIBFIGURA                        PERIPI  NUMBER(12,4)                                                                                               %IPI.            OPERACIONAL                        —
PCTRIBFIGURA                         VLIPI  NUMBER(18,6)                                                                                            Vlr.IPI.            OPERACIONAL                        —
PCTRIBFIGURA                        PERCST  NUMBER(12,4)                                                                                             %ST NF.            OPERACIONAL                        —
PCTRIBFIGURA                    VLIPIPORKG  NUMBER(18,6)                                                                                     Vlr.IPI por KG.            OPERACIONAL                        —
PCTRIBFIGURA                    TIPOCALCST   VARCHAR2(1)                                                                              Tipo de calculo do ST.            OPERACIONAL                        —
PCTRIBFIGURA                          VLST  NUMBER(18,6)                                                                                         Vlr. ST NF.            OPERACIONAL                        —
PCTRIBFIGURA                       PERCIVA  NUMBER(12,4)                                                                                               %IVA.            OPERACIONAL                        —
PCTRIBFIGURA                    REDBASEIVA  NUMBER(18,6)                                                                                  %Redução base IVA.            OPERACIONAL                        —
PCTRIBFIGURA                 PERCBASEREDST  NUMBER(18,6)                                                                                   %Redução Base ST.            OPERACIONAL                        —
PCTRIBFIGURA                       VLPAUTA  NUMBER(18,6)                                                                                       Vlr Pauta ST.            OPERACIONAL                        —
PCTRIBFIGURA               VLADICIONALBCST  NUMBER(18,6)                                                                           Vlr Adicional B.Calc. ST.            OPERACIONAL                        —
PCTRIBFIGURA                   PERCALIQINT  NUMBER(12,4)                                                                                  %Alíquota Interna.            OPERACIONAL                        —
PCTRIBFIGURA                   PERCALIQEXT  NUMBER(12,4)                                                                                  %Alíquota Externa.            OPERACIONAL                        —
PCTRIBFIGURA                REDBASEALIQEXT  NUMBER(18,6)                                                                        %Redução base Alíq. Externa.            OPERACIONAL                        —
PCTRIBFIGURA               PERCALIQEXTGUIA  NUMBER(12,4)                                                                          %Alíquota Externa ST Guia.            OPERACIONAL                        —
PCTRIBFIGURA             APLICPERCIVAPAUTA   VARCHAR2(1)                                                                       Aplica %IVA sobre a Pauta ST.            OPERACIONAL                        —
PCTRIBFIGURA            PERCICMSFRETEFOBST  NUMBER(12,4)                                                                         %ICMS Frete Fob sobre o ST.            OPERACIONAL                        —
PCTRIBFIGURA             PERCDESPADICIONAL  NUMBER(18,6)                                                                                   %Desp. Adicional.            OPERACIONAL                        —
PCTRIBFIGURA                    PERCIVABCR  NUMBER(12,4)                                                                                         %IVA - BCR.            OPERACIONAL                        —
PCTRIBFIGURA                 REDBASEIVABCR  NUMBER(18,6)                                                                            %Redução base IVA - BCR.            OPERACIONAL                        —
PCTRIBFIGURA                    VLPAUTABCR  NUMBER(18,6)                                                                                 Vlr Pauta ST - BCR.            OPERACIONAL                        —
PCTRIBFIGURA             REDBASEALIQEXTBCR  NUMBER(18,6)                                                                  %Redução base Alíq. Externa - BCR.            OPERACIONAL                        —
PCTRIBFIGURA            VLADICIONALBCSTBCR  NUMBER(18,6)                                                                    Vlr Adicional B.Calc. ST. - BCR.            OPERACIONAL                        —
PCTRIBFIGURA                PERCALIQINTBCR  NUMBER(12,4)                                                                            %Alíquota Interna - BCR.            OPERACIONAL                        —
PCTRIBFIGURA                PERCALIQEXTBCR  NUMBER(12,4)                                                                            %Alíquota Externa - BCR.            OPERACIONAL                        —
PCTRIBFIGURA         PERCICMSFRETEFOBSTBCR  NUMBER(12,4)                                                                   %ICMS Frete Fob sobre o ST - BCR.            OPERACIONAL                        —
PCTRIBFIGURA               PISCOFINSRETIDO   VARCHAR2(1)                                                                                  PIS/COFINS Retido.            OPERACIONAL                        —
PCTRIBFIGURA                        PERPIS  NUMBER(12,4)                                                                                               %PIS.            OPERACIONAL                        —
PCTRIBFIGURA                     VLCREDPIS  NUMBER(18,6)                                                                                    Vlr.Crédito PIS.            OPERACIONAL                        —
PCTRIBFIGURA                     PERCOFINS  NUMBER(12,4)                                                                                            %COFINS.            OPERACIONAL                        —
PCTRIBFIGURA                    VLCREDICMS  NUMBER(18,6)                                                                                 Vlr.Crédito COFINS.            OPERACIONAL                        —
PCTRIBFIGURA                   VLPAUTAICMS  NUMBER(18,6)                                                                                     Vlr.Pauta ICMS.            OPERACIONAL                        —
PCTRIBFIGURA                       PERCICM  NUMBER(12,4)                                                                                              %ICMS.            OPERACIONAL                        —
PCTRIBFIGURA                   PERCREDICMS  NUMBER(12,4)                                                                                      %Crédito ICMS.            OPERACIONAL                        —
PCTRIBFIGURA                    PERCICMRED  NUMBER(12,4)                                                                                      %Redução ICMS.            OPERACIONAL                        —
PCTRIBFIGURA                PERCBASEREDENT  NUMBER(10,4)                                                                                                   .            OPERACIONAL                        —
PCTRIBFIGURA                   PERCSUFRAMA  NUMBER(12,4)                                                                                           %SUFRAMA.            OPERACIONAL                        —
PCTRIBFIGURA                     VLSUFRAMA  NUMBER(18,6)                                                                                        Vlr.SUFRAMA.            OPERACIONAL                        —
PCTRIBFIGURA              PERCDIFALIQUOTAS   NUMBER(8,4)                                                                            %Diferença de alíquotas.            OPERACIONAL                        —
PCTRIBFIGURA                VLDIFALIQUOTAS  NUMBER(18,6)                                                                         Vlr.Diferença de alíquotas.            OPERACIONAL                        —
PCTRIBFIGURA                     PERCFRETE  NUMBER(18,6)                                                                                         %Frete CIF.            OPERACIONAL                        —
PCTRIBFIGURA                       VLFRETE  NUMBER(12,6)                                                                                      Vlr.Frete CIF.            OPERACIONAL                        —
PCTRIBFIGURA                  PERCFRETEFOB  NUMBER(18,6)                                                                                         %Frete FOB.            OPERACIONAL                        —
PCTRIBFIGURA                  VLFRETEPORKG  NUMBER(18,6)                                                                                      Vlr.Frete FOB.            OPERACIONAL                        —
PCTRIBFIGURA              PERCDESPDENTRONF  NUMBER(12,4)                                                                                 %Desp.Dentro da NF.            OPERACIONAL                        —
PCTRIBFIGURA                VLDESPDENTRONF  NUMBER(18,6)                                                                               Vlr.Desp.Dento da NF.            OPERACIONAL                        —
PCTRIBFIGURA                    PERCSEGURO  NUMBER(12,4)                                                                                            %Seguro.            OPERACIONAL                        —
PCTRIBFIGURA                      VLSEGURO  NUMBER(18,6)                                                                                         Vlr.Seguro.            OPERACIONAL                        —
PCTRIBFIGURA                PERCDESPFORANF  NUMBER(12,4)                                                                                   %Desp.Fora da NF.            OPERACIONAL                        —
PCTRIBFIGURA                   PERCDESPFIN  NUMBER(18,6)                                                                                Vlr.Desp.Fora da NF.            OPERACIONAL                        —
PCTRIBFIGURA                     SITTRIBUT   VARCHAR2(3)                                                                                Situação Tributária.            OPERACIONAL                        —
PCTRIBFIGURA                  CODFISCALENT   NUMBER(8,0)                                                                               Cód.Fiscal - Entrada. CHAVE ESTRANGEIRA (FK)                      PCCFO
PCTRIBFIGURA           CODFISCALENTBONIFIC   NUMBER(8,0)                                                                   Cód.Fiscal - Entrada bonificação. CHAVE ESTRANGEIRA (FK)                      PCCFO
PCTRIBFIGURA                CODFISCALENTSR   NUMBER(8,0)                                                               Cód.Fiscal - Entrada simples remessa. CHAVE ESTRANGEIRA (FK)                      PCCFO
PCTRIBFIGURA            CODFISCALENTTRANSF   NUMBER(8,0)                                                                 Cód.Fiscal - Entrada transferência. CHAVE ESTRANGEIRA (FK)                      PCCFO
PCTRIBFIGURA               CODFISCALCONSIG   NUMBER(8,0)                                                                   Cód.Fiscal - Entrada consignação. CHAVE ESTRANGEIRA (FK)                      PCCFO
PCTRIBFIGURA            CODFISCALCONSIGFAT   NUMBER(8,0)                                                                 Cód.Fiscal - Entrada consig.fatura. CHAVE ESTRANGEIRA (FK)                      PCCFO
PCTRIBFIGURA                    DTCADASTRO          DATE                                                                                   Data de cadastro.            OPERACIONAL                        —
PCTRIBFIGURA                     PERPISIMP   NUMBER(8,2)                                Valor percentual do PIS que incide sobre a mercadoria de importação.            OPERACIONAL                        —
PCTRIBFIGURA                  PERCOFINSIMP   NUMBER(8,2)                             Valor percentual do COFINS que incide sobre a mercadoria de importação.            OPERACIONAL                        —
PCTRIBFIGURA                PERCIMPORTACAO   NUMBER(8,2)         Valor percentual do Imposto de Importação (II) que incide sobre a mercadoria de importação.            OPERACIONAL                        —
PCTRIBFIGURA              PERCICMSDIFERIDO   NUMBER(8,4)                      Valor percentual do ICMS Diferido que incide sobre a mercadoria de importação.            OPERACIONAL                        —
PCTRIBFIGURA               PERCDESCICMSDIF   NUMBER(8,4)          Valor percentual do desconto do ICMS Diferido que incide sobre a mercadoria de importação.            OPERACIONAL                        —
PCTRIBFIGURA                    VLPAUTAIPI  NUMBER(18,6)                                                       Valor da pauta do IPI na tabela PCTRIBFIGURA.            OPERACIONAL                        —
PCTRIBFIGURA            SITTRIBUTDEVFORNEC   VARCHAR2(3)                                                            SITUAÇÃO TRIBUTARIA DEVOLUÇÃO FORNECEDOR            OPERACIONAL                        —
PCTRIBFIGURA            CODFISCALDEVFORNEC   NUMBER(8,0)                                                                          CFOP DEVOLUÇÃO FORNECEDOR             OPERACIONAL                        —
PCTRIBFIGURA                      VLIPIIMP  NUMBER(12,6)                                  Valor do IPI fixo por unidade de compra nas entradas de Importação            OPERACIONAL                        —
PCTRIBFIGURA           APLICREDBASEIVAPLIQ   VARCHAR2(1)                                                              Aplicar redução base IVA preço liquido            OPERACIONAL                        —
PCTRIBFIGURA        APLICREDBASEIVAPLIQBCR   VARCHAR2(1)                                                          Aplicar redução base IVA preço liquido BCR            OPERACIONAL                        —
PCTRIBFIGURA                   PERCMVAORIG  NUMBER(12,4)                                             Percentual de MVA Original para cálculo do MVA ajustado            OPERACIONAL                        —
PCTRIBFIGURA              VLPAUTAPISCOFINS  NUMBER(18,6)                                                                              Valor pauta PIS/COFINS            OPERACIONAL                        —
PCTRIBFIGURA               USAPISCOFINSLIT   VARCHAR2(1)                                                                         Usa PIS/COFINS por litragem            OPERACIONAL                        —
PCTRIBFIGURA              BASEPISCOFINSLIT  NUMBER(18,6)                                                                        Base PIS/COFINS por litragem            OPERACIONAL                        —
PCTRIBFIGURA                      VLPISLIT  NUMBER(18,6)                                                                              Valor PIS por litragem            OPERACIONAL                        —
PCTRIBFIGURA                   VLCOFINSLIT  NUMBER(18,6)                                                                           Valor COFINS por litragem            OPERACIONAL                        —
PCTRIBFIGURA           CODSITTRIBPISCOFINS   NUMBER(3,0)                                      Indica o Código da Situação Tributária Referente ao PIS/COFINS            OPERACIONAL                        —
PCTRIBFIGURA               CODFISCALENTTV9   NUMBER(8,0)                                                            Apresenta o Código fiscal de entrada TV9            OPERACIONAL                        —
PCTRIBFIGURA  GERAICMSLIVROFISCALDEVFORNEC   VARCHAR2(1)                                                     Gerar icms livro fiscal na devolução fornecedor            OPERACIONAL                        —
PCTRIBFIGURA        CODSITTRIBPISCOFINSDEV   NUMBER(3,0)                                                     Código Situação Tributaria PIS/COFINS devolução            OPERACIONAL                        —
PCTRIBFIGURA                  SITTRIBUTENT   VARCHAR2(3)                                                                  Código situação tributaria entrada            OPERACIONAL                        —
PCTRIBFIGURA                  SITTRIBUTDEV   VARCHAR2(3)                                                                Código situação tributaria devolucao            OPERACIONAL                        —
PCTRIBFIGURA            PERCCARGATRIBMEDIA  NUMBER(18,6) Percentual de carga tributária média, utilizado no SEFAZ MT para calculo da substituição tributária            OPERACIONAL                        —
PCTRIBFIGURA                   IPIPORVALOR   VARCHAR2(1)                                                      Define se o produto utiliza IPI com valor fixo            OPERACIONAL                        —
PCTRIBFIGURA               CALCCREDIPICONT   VARCHAR2(1)                                                    Calcula crédito IPI custo contabil na importação            OPERACIONAL                        —
PCTRIBFIGURA      GERABASEPISCOFINSSEMALIQ   VARCHAR2(1)    Defina se deve gerar base de PIS/CONFINS mesmo quando não for informado aliquotas de PIS/CONFINS            OPERACIONAL                        —
PCTRIBFIGURA    PERCICMSBASEICMSANTECIPADO  NUMBER(12,4)                                                                  Aliq. Para base do ICMS antecipado            OPERACIONAL                        —
PCTRIBFIGURA                  CODSITTRIBST   VARCHAR2(2)                                                           GRAVAR O CÓDIGO DA SITUAÇÃO TRIBUTÁRIA ST            OPERACIONAL                        —
PCTRIBFIGURA               PERCIPISUSPENSO  NUMBER(12,4)                                                                          Percentual do IPI suspenso            OPERACIONAL                        —
PCTRIBFIGURA                 VLIPISUSPENSO  NUMBER(18,6)                                                                               Valor do IPI suspenso            OPERACIONAL                        —
PCTRIBFIGURA        CONSIISUSPENSOBASEICMS   VARCHAR2(1)                                                                    Considera II Suspenso base ICMS.            OPERACIONAL                        —
PCTRIBFIGURA       CONSIPISUSPENSOBASEICMS   VARCHAR2(1)                                                                   Considera IPI Suspenso base ICMS.            OPERACIONAL                        —
PCTRIBFIGURA             CODFISCALCOCOMPRA   NUMBER(8,0)                                                                        CFOP Compra e Ordem - Compra            OPERACIONAL                        —
PCTRIBFIGURA            CODFISCALCOREMESSA   NUMBER(8,0)                                                                       CFOP Compra e Ordem - Remessa            OPERACIONAL                        —
PCTRIBFIGURA             PERCIVAICMANTECIP  NUMBER(12,4)                                                                      Percentual IVA ICMS Antecipado            OPERACIONAL                        —
PCTRIBFIGURA         PERCALIQINTICMANTECIP  NUMBER(12,4)                                                         Percentual Aliquota Interna ICMS Antecipado            OPERACIONAL                        —
PCTRIBFIGURA         PERCALIQEXTICMANTECIP  NUMBER(12,4)                                                        Percentual Aliquota Externa  ICMS Antecipado            OPERACIONAL                        —
PCTRIBFIGURA             CODFISCALENTOPLOG   NUMBER(8,0)                                                    Código Fiscal Entrada Transf. Operador Logístico            OPERACIONAL                        —
PCTRIBFIGURA             CODFISCALDEVOPLOG   NUMBER(8,0)                                                  Código Fiscal Devolução Transf. Operador Logístico            OPERACIONAL                        —
PCTRIBFIGURA      VLADICIONALBCICMSANTECIP  NUMBER(18,6)                                                                Valor adicional base Icms Antecipado            OPERACIONAL                        —
PCTRIBFIGURA  APLICPERCIVAPAUTAICMSANTECIP   VARCHAR2(1)                                                     Aplica IVA sobre valor de pauta ICMS antecipado            OPERACIONAL                        —
PCTRIBFIGURA   PERCICMSFRETEFOBICMSANTECIP  NUMBER(12,4)                                                            % ICMS Frete FOB p/ calc.Icms Antecipado            OPERACIONAL                        —
PCTRIBFIGURA        PERCMVAORIGICMSANTECIP  NUMBER(12,4)                                                                      % IVA Original ICMS Antecipado            OPERACIONAL                        —
PCTRIBFIGURA PERCCARGATRIBMEDIAICMSANTECIP  NUMBER(18,6)                                                            % Carga Média tributária Icms Antecipado            OPERACIONAL                        —
PCTRIBFIGURA         REDBASEIVAICMSANTECIP  NUMBER(18,6)                                                                       % Redução IVA Icms Antecipado            OPERACIONAL                        —
PCTRIBFIGURA     REDBASEALIQEXTICMSANTECIP  NUMBER(18,6)                                                         % Redução Aliquota externa ICMS Antecipado.            OPERACIONAL                        —
PCTRIBFIGURA        GERAICMSLIVROFISCALENT   VARCHAR2(1)                                                                           Gera ICMS no Livro fiscal            OPERACIONAL                        —
PCTRIBFIGURA                PERCIISUSPENSO   NUMBER(8,4)                                                                              Percentual II Suspenso            OPERACIONAL                        —
PCTRIBFIGURA               PERCOFINSCALCDI   NUMBER(8,4)                                                                         Percentual CODFINS Suspenso            OPERACIONAL                        —
PCTRIBFIGURA                  PERPISCALCDI   NUMBER(8,4)                                                                             Percentual PIS Suspenso            OPERACIONAL                        —
PCTRIBFIGURA       UTILIZACREDREDPISCOFINS   VARCHAR2(1)                                                                   Utiliza aliq. PIS/COFINS Suspenso            OPERACIONAL                        —
PCTRIBFIGURA                       CODCEST   VARCHAR2(7)                                                                                                 Sem descrição            OPERACIONAL                        —
PCTRIBFIGURA                    CODCESTDEV   VARCHAR2(7)                                                                                                 Sem descrição            OPERACIONAL                        —
PCTRIBFIGURA                    PERCFUNCEP  NUMBER(18,6)                                                                                Percentual de FUNCEP            OPERACIONAL                        —
PCTRIBFIGURA                      PERCFECP  NUMBER(18,6)                                                                                  Percentual de FECP            OPERACIONAL                        —
PCTRIBFIGURA            CODFISCALREMENTFUT  NUMBER(10,0)                                                                   Cod.Fiscal Remessa Entrega Futura            OPERACIONAL                        —
PCTRIBFIGURA            CODFISCALENTENTFUT  NUMBER(10,0)                                                                   Cod.Fiscal Entrada Entrega futura            OPERACIONAL                        —
PCTRIBFIGURA               SITTRIBUTENTFUT   VARCHAR2(3)                                                                          Sit.Tribut. Entrega Futura            OPERACIONAL                        —
PCTRIBFIGURA                      PERCIVA2  NUMBER(12,4)                                                                            Alíquota de ST Outorgado            OPERACIONAL                        —
PCTRIBFIGURA         CODFISCALBENEFICSAIDA  NUMBER(10,0)                                                                      CFOP saída para beneficiamento            OPERACIONAL                        —
PCTRIBFIGURA       CODFISCALBENEFICRETORNO  NUMBER(10,0)                                                            CFOP remessa de retorno da materia prima            OPERACIONAL                        —
PCTRIBFIGURA       CODFISCALBENEFICENTRADA  NUMBER(10,0)                                                                     CFOP entrada de produto acabado            OPERACIONAL                        —
PCTRIBFIGURA         SITTRIBUTBENEFICSAIDA   VARCHAR2(3)                                                                 SITTRIBUT saída para beneficiamento            OPERACIONAL                        —
PCTRIBFIGURA       SITTRIBUTBENEFICRETORNO   VARCHAR2(3)                                                       SITTRIBUT remessa de retorno da materia prima            OPERACIONAL                        —
PCTRIBFIGURA       SITTRIBUTBENEFICENTRADA   VARCHAR2(3)                                                                SITTRIBUT entrada de produto acabado            OPERACIONAL                        —
PCTRIBFIGURA           PERCICMSDESONERACAO  NUMBER(12,4)                                                                      Percentual de ICMS Desoneração            OPERACIONAL                        —
PCTRIBFIGURA  USAMAIORVALORPARACALCULOICMS   VARCHAR2(1)                              Usa maior valor para calculo do ICMS (Pauta de ICMS e preço de compra)            OPERACIONAL                        —
PCTRIBFIGURA                USABASESTNOFCP   VARCHAR2(1)                                                                  Base FCP ST - Considera base do ST            OPERACIONAL                        —
PCTRIBFIGURA            USAICMSDESONERACAO   VARCHAR2(1)                                                Indica se o ICMS desonerado será aproveitado na nota            OPERACIONAL                        —
PCTRIBFIGURA       USABASEREDICMSPRESUMIDO   VARCHAR2(1)                                                       Utilizar Base Reduzida para Crédito Presumido            OPERACIONAL                        —
PCTRIBFIGURA   USAMAIORVALORPARACALCULOIPI   VARCHAR2(1)                                           Considera maior entre Preço Líquido e Pauta IPI/Valor IPI            OPERACIONAL                        —
PCTRIBFIGURA               ALIQEFETIVAFEEF  NUMBER(12,4)                                                                                 Aliq. Efetiva Feef.            OPERACIONAL                        —
PCTRIBFIGURA                       IVAFEEF  NUMBER(12,4)                                                                                          Iva Feef.             OPERACIONAL                        —
PCTRIBFIGURA               ALIQINTERNAFEEF  NUMBER(12,4)                                                                                 Aliq. Interna Feef.            OPERACIONAL                        —
PCTRIBFIGURA               ALIQEXTERNAFEEF  NUMBER(12,4)                                                                                 Aliq. Externa Feef.            OPERACIONAL                        —
PCTRIBFIGURA       PERCCREDALIQEXTERNAFEEF  NUMBER(12,4)                                                        Percentual de credito de aliq. externa Feef.            OPERACIONAL                        —
PCTRIBFIGURA               PERCSTSAIDAFEEF  NUMBER(12,4)                                                                           Percentual ST saida Feef.            OPERACIONAL                        —
PCTRIBFIGURA                      PERCFEEF  NUMBER(12,4)                                                                                    Percentual Feef.            OPERACIONAL                        —
PCTRIBFIGURA               CALCIPILITRAGEM   VARCHAR2(1)                                                                           Calcular IPI por litragem            OPERACIONAL                        —
PCTRIBFIGURA                 VLIPILITRAGEM NUMBER(22,10)                                                                           Valor de IPI por litragem            OPERACIONAL                        —
PCTRIBFIGURA                     USASYSTAX   VARCHAR2(1)                                                                                          Usa SYSTAX            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*