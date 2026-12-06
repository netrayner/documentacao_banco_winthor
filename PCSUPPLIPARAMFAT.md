# 📊 Tabela: PCSUPPLIPARAMFAT

### Estrutura de Colunas e Restrições

          Tabela              Coluna Tipo/Tamanho                                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUPPLIPARAMFAT          CONDFINANC  VARCHAR2(9)                                                                    Condição de Financiamento            OPERACIONAL                        —
PCSUPPLIPARAMFAT       DTFATURAMENTO         DATE                                                                          Data do Faturamento            OPERACIONAL                        —
PCSUPPLIPARAMFAT             DTVENC1         DATE                                                                        Data do 1º Vencimento            OPERACIONAL                        —
PCSUPPLIPARAMFAT               PLANO  NUMBER(2,0)                                                                       Quantidade de parcelas            OPERACIONAL                        —
PCSUPPLIPARAMFAT         COEFICIENTE NUMBER(18,6)                                     Coeficiente suppliercard - Parametrização de faturamento            OPERACIONAL                        —
PCSUPPLIPARAMFAT                TAXA NUMBER(13,4)                                            Taxa suppliercard - Parametrização de faturamento            OPERACIONAL                        —
PCSUPPLIPARAMFAT QTDDIASPGTOPARCEIRO  NUMBER(2,0) Quantidade de dias para o pagamento do parceiro suppliercard - Parametrização de faturamento            OPERACIONAL                        —
PCSUPPLIPARAMFAT              FILIAL  VARCHAR2(4)                                                             Código da filial na suppliercard            OPERACIONAL                        —
PCSUPPLIPARAMFAT          TIPOPESSOA  VARCHAR2(1)                                                            0=Física,  1=Jurídica, NULL=Ambos            OPERACIONAL                        —
PCSUPPLIPARAMFAT         TIPOCLIENTE  VARCHAR2(5)                                         Código do tipo de cliente cadastrado na suppliercard            OPERACIONAL                        —
PCSUPPLIPARAMFAT        TIPOOPERACAO  VARCHAR2(2)                                                                       0=Padrão, 1=Pague Flex            OPERACIONAL                        —
PCSUPPLIPARAMFAT  QTDIASVENCPARCELA1  NUMBER(5,0)                                                     Qtde de dias para o primeiro vencimento.            OPERACIONAL                        —
PCSUPPLIPARAMFAT    VLRTXANTECIPACAO NUMBER(18,6)                                                                          Taxa de Antecipação            OPERACIONAL                        —
PCSUPPLIPARAMFAT         CODEMSUPPLI  VARCHAR2(2)                                       Código da empresa parceira informado pela Suppliercard            OPERACIONAL                        —
PCSUPPLIPARAMFAT   VLRTXCANCELAMENTO NUMBER(18,6)                                                                         Taxa de Cancelamento            OPERACIONAL                        —
PCSUPPLIPARAMFAT    VLRTXPRORROGACAO NUMBER(18,6)                                                                          Taxa de Prorrogação            OPERACIONAL                        —
PCSUPPLIPARAMFAT        TIPOCONDICAO  NUMBER(1,0)                                                           Tipo de Condição: 1=Padrão, 0=Flex            OPERACIONAL                        —
PCSUPPLIPARAMFAT     QTDDIASPROXVENC  NUMBER(5,0)                                           Qtde de dias para cálculo dos próximos vencimentos            OPERACIONAL                        —
PCSUPPLIPARAMFAT                  ID  NUMBER(8,0)                                                                              Chave da tabela            OPERACIONAL                        —
PCSUPPLIPARAMFAT          DTMXSALTER         DATE                                                                                          Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*