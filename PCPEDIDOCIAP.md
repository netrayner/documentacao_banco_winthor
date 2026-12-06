# 📊 Tabela: PCPEDIDOCIAP

### Estrutura de Colunas e Restrições

      Tabela                       Coluna  Tipo/Tamanho                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDIDOCIAP                       NUMPED  NUMBER(10,0)                                                             Número do Pedido    CHAVE PRIMÁRIA (PK)                        —
PCPEDIDOCIAP                    DTEMISSAO          DATE                                                                 Data emissão            OPERACIONAL                        —
PCPEDIDOCIAP                    CODFORNEC   NUMBER(6,0)                                                         Código do Fornecedor            OPERACIONAL                        —
PCPEDIDOCIAP                    CODFILIAL   VARCHAR2(2)                                                             Código da filial            OPERACIONAL                        —
PCPEDIDOCIAP                      VLTOTAL  NUMBER(12,2)                                                        Valor total do pedido            OPERACIONAL                        —
PCPEDIDOCIAP                   VLENTREGUE  NUMBER(12,2)                                                     Valor entregue do pedido            OPERACIONAL                        —
PCPEDIDOCIAP                 TIPODESCARGA   VARCHAR2(1)                                                               Tipo do pedido            OPERACIONAL                        —
PCPEDIDOCIAP                 CODCOMPRADOR   NUMBER(8,0)                                                          Código do Comprador            OPERACIONAL                        —
PCPEDIDOCIAP                   CODPARCELA   NUMBER(6,0)                                  Código parcelamento contas a pagar previsto            OPERACIONAL                        —
PCPEDIDOCIAP                    DTPREVENT          DATE                                                     Data previsão de entrega            OPERACIONAL                        —
PCPEDIDOCIAP                          OBS VARCHAR2(100)                                                                 Observação 1            OPERACIONAL                        —
PCPEDIDOCIAP                         OBS2 VARCHAR2(100)                                                                 Observação 2            OPERACIONAL                        —
PCPEDIDOCIAP                         OBS3 VARCHAR2(100)                                                                 Observação 3            OPERACIONAL                        —
PCPEDIDOCIAP                         OBS4 VARCHAR2(100)                                                                 Observação 4            OPERACIONAL                        —
PCPEDIDOCIAP                         OBS5 VARCHAR2(100)                                                                 Observação 5            OPERACIONAL                        —
PCPEDIDOCIAP                         OBS6 VARCHAR2(100)                                                                 Observação 6            OPERACIONAL                        —
PCPEDIDOCIAP                         OBS7 VARCHAR2(100)                                                                 Observação 7            OPERACIONAL                        —
PCPEDIDOCIAP                 TIPOFRETEFOB   VARCHAR2(3)                                                                Tipo de frete            OPERACIONAL                        —
PCPEDIDOCIAP                CODFUNCLIBERA   NUMBER(8,0)                                           Código usuário liberação do pedido            OPERACIONAL                        —
PCPEDIDOCIAP                     DTLIBERA          DATE                                                     Data liberação do pedido            OPERACIONAL                        —
PCPEDIDOCIAP                CODROTINALANC   NUMBER(4,0)                                                    Rotina inclusão do pedido            OPERACIONAL                        —
PCPEDIDOCIAP              CODFUNCINCLUSAO   NUMBER(8,0)                                            Código usuário inclusão do pedido            OPERACIONAL                        —
PCPEDIDOCIAP             CODFUNCALTERACAO   NUMBER(8,0)                                           Código usuário alteração do pedido            OPERACIONAL                        —
PCPEDIDOCIAP               CALCIPICOMDESC   VARCHAR2(1)                                          Calcular IPI com desconto comercial            OPERACIONAL                        —
PCPEDIDOCIAP            CALCIPICOMFRETENF   VARCHAR2(1)                                                   Calcular IPI com Frete CIF            OPERACIONAL                        —
PCPEDIDOCIAP    DEDUZIRSUFRAMACALCCREDICM   VARCHAR2(1)                      Deduzir SUFRAMA da base de calculo do Crédido Presumido            OPERACIONAL                        —
PCPEDIDOCIAP    DEDUZIRSUFRAMACALCCREDPIS   VARCHAR2(1)                            Deduzir SUFRAMA da base de calculo do PIS/COFINS.            OPERACIONAL                        —
PCPEDIDOCIAP    UTILIZAOUTRASDESPCALCICMS   VARCHAR2(1)                      Utiliza Outras Despesas/Seguro base de calculo do ICMS.            OPERACIONAL                        —
PCPEDIDOCIAP     CALCSUFRAMASOBREPLIQUIDO   VARCHAR2(1)                     Considera Desconto Comercial base de calculo do SUFRAMA.            OPERACIONAL                        —
PCPEDIDOCIAP      DEDUZIRSUFRAMABCSTALIQ1   VARCHAR2(1)                                  Considera SUFRAMA da base de calculo do ST.            OPERACIONAL                        —
PCPEDIDOCIAP       CALCULAPISCOFINSCOMIPI   VARCHAR2(1)                              Considera IPI da base de calculo do PIS/COFINS.            OPERACIONAL                        —
PCPEDIDOCIAP            CONSSTNFPISCOFINS   VARCHAR2(1)                            Considera ST NF da base de calculo do PIS/COFINS.            OPERACIONAL                        —
PCPEDIDOCIAP       USAPERCICMSNAALIQEXTST   VARCHAR2(1)            Utiliza alíquota de ICMS da NF do calculo do ST alíquota externa.            OPERACIONAL                        —
PCPEDIDOCIAP                     ISENTOST   VARCHAR2(1)                                                                 Isento de ST            OPERACIONAL                        —
PCPEDIDOCIAP           CALCULARIPIPESOLIQ   VARCHAR2(1)                            Calcular IPI por Quilo utilizando o pelo Líquido.            OPERACIONAL                        —
PCPEDIDOCIAP       CONSIPICALCBASECREPRES   VARCHAR2(1)                       Considera IPI da base de calculo do Crédito Presumido.            OPERACIONAL                        —
PCPEDIDOCIAP            CONSIPICALCBASEST   VARCHAR2(1)                                      Considera IPI da base de calculo do ST.            OPERACIONAL                        —
PCPEDIDOCIAP          UTILIZADESCCALCICMS   VARCHAR2(1)                          Utiliza Desconto Comercial base de cálculo do ICMS.            OPERACIONAL                        —
PCPEDIDOCIAP            UTILIZADESCCALCST   VARCHAR2(1)                            Utiliza Desconto Comercial base de cálculo do ST.            OPERACIONAL                        —
PCPEDIDOCIAP     UTILIZAOUTRASDESPCALCIPI   VARCHAR2(1)                       Utiliza Outras Despesas/Seguro base de calculo do IPI.            OPERACIONAL                        —
PCPEDIDOCIAP         UTILIZAFRETECALCICMS   VARCHAR2(1)                                 Utiliza Frete CIF na base de calculo do ICMS            OPERACIONAL                        —
PCPEDIDOCIAP    UTILIZAOUTDESPCALCSUFRAMA   VARCHAR2(1)                    Utiliza Outras Despesas/Seguro base de calculo do SUFRAMA            OPERACIONAL                        —
PCPEDIDOCIAP      DEDFRETECIFCREDPRESICMS   VARCHAR2(1)                       Utiliza Frete CIF na base de calculo do ICMS Presumido            OPERACIONAL                        —
PCPEDIDOCIAP         CONSMAIORICMSVLPAUTA   VARCHAR2(1) Considera maior valor entre o %IVA e Valor de Pauta p/ calculo da Base ICMS.            OPERACIONAL                        —
PCPEDIDOCIAP USAOUTRASDESPSEGUROPISCOFINS   VARCHAR2(1)                 Utiliza Outras Despesas/Seguro base de calculo do PIS/COFINS            OPERACIONAL                        —
PCPEDIDOCIAP           UTILIZAIPICALCICMS   VARCHAR2(1)                                       Utiliza IPI na base de calculo do ICMS            OPERACIONAL                        —
PCPEDIDOCIAP                  USADRAWBACK   VARCHAR2(1)                                                                 Usa Drawback            OPERACIONAL                        —
PCPEDIDOCIAP                     DTCANCEL          DATE                                               Data do Cancelamento do Pedido            OPERACIONAL                        —
PCPEDIDOCIAP                CODFUNCCANCEL   NUMBER(8,0)                                          Código do usuário cancelou o pedido            OPERACIONAL                        —
PCPEDIDOCIAP                NUMNEGOCIACAO  NUMBER(12,0)                                                         Número da negociação            OPERACIONAL                        —
PCPEDIDOCIAP               CODFORNECFRETE   NUMBER(6,0)                                              Código do fornecedor Transporte            OPERACIONAL                        —
PCPEDIDOCIAP                     CODCONTA  NUMBER(10,0)                                                              Código da conta            OPERACIONAL                        —
PCPEDIDOCIAP                DTCOMPETENCIA          DATE                                                          Data da competência            OPERACIONAL                        —
PCPEDIDOCIAP              TIPOFRETECIFFOB   VARCHAR2(1)                                   Modalidade de Frete que Transportou a Nota            OPERACIONAL                        —
PCPEDIDOCIAP          CALCDIFALIQUOTAICMS   VARCHAR2(4)                       Tipo de calculo de diferença de alíquota (Sistemática)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*