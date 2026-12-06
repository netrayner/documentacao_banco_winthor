# 📊 Tabela: PCLOGCUSTO

### Estrutura de Colunas e Restrições

    Tabela                Coluna  Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGCUSTO               CODPROD   NUMBER(6,0)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO               CODFUNC   NUMBER(8,0)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO          CUSTOCONTANT  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO          CUSTOREALANT  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO           CUSTOFINANT  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO           CUSTOREPANT  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO        CUSTOULTENTANT  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO        VALORULTENTANT  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO                  DATA          DATE                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO                ROTINA  VARCHAR2(40)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO             CUSTOCONT  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO             CUSTOREAL  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO              CUSTOFIN  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO              CUSTOREP  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO           CUSTOULTENT  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO           VALORULTENT  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO             CODFILIAL   VARCHAR2(2)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO                RECNUM   NUMBER(8,0)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO     CUSTOULTENTFINANT  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO        CUSTOULTENTFIN  NUMBER(18,6)                                                 Sem descrição            OPERACIONAL                        —
PCLOGCUSTO                   OBS VARCHAR2(100)                                Indica a observação.            OPERACIONAL                        —
PCLOGCUSTO       CUSTOPROXCOMPRA  NUMBER(18,6)                   Indica o custo da próxima compra.            OPERACIONAL                        —
PCLOGCUSTO    CUSTOPROXCOMPRAANT  NUMBER(18,6)          Indica o custo da próxima compra anterior.            OPERACIONAL                        —
PCLOGCUSTO           CUSTOFORNEC  NUMBER(18,6)                       Indica o custo do fornecedor.            OPERACIONAL                        —
PCLOGCUSTO        CUSTOFORNECANT  NUMBER(18,6)              Indica o custo do fornecedor anterior.            OPERACIONAL                        —
PCLOGCUSTO     CUSTOULTPEDCOMPRA  NUMBER(18,6)          Indica o custo do último pedido de compra.            OPERACIONAL                        —
PCLOGCUSTO  CUSTOULTPEDCOMPRAANT  NUMBER(18,6) Indica o custo do último pedido de compra anterior.            OPERACIONAL                        —
PCLOGCUSTO                NUMFCI  VARCHAR2(36)                    Ficha de Conteúdo de Importação.            OPERACIONAL                        —
PCLOGCUSTO       VLPARCELAIMPFCI  NUMBER(18,6)                         Valor da Parcela Importada.            OPERACIONAL                        —
PCLOGCUSTO    PERCCONTEUDOIMPFCI   NUMBER(5,2)                             Conteúdo de Importação.            OPERACIONAL                        —
PCLOGCUSTO       VLIMPORTACAOFCI  NUMBER(18,6)                                Valor de Importação.            OPERACIONAL                        —
PCLOGCUSTO             NUMFCIANT  VARCHAR2(36)           Ficha de Conteúdo de Importação Anterior.            OPERACIONAL                        —
PCLOGCUSTO    VLPARCELAIMPFCIANT  NUMBER(18,6)                Valor da Parcela Importada Anterior.            OPERACIONAL                        —
PCLOGCUSTO PERCCONTEUDOIMPFCIANT   NUMBER(5,2)                    Conteúdo de Importação Anterior.            OPERACIONAL                        —
PCLOGCUSTO    VLIMPORTACAOFCIANT  NUMBER(18,6)                       Valor de Importação Anterior.            OPERACIONAL                        —
PCLOGCUSTO           CUSTOFISCAL  NUMBER(18,6)                                        CUSTO FISCAL            OPERACIONAL                        —
PCLOGCUSTO        CUSTOFISCALANT  NUMBER(18,6)                               CUSTO FISCAL ANTERIOR            OPERACIONAL                        —
PCLOGCUSTO     CUSTOULTENTFISCAL  NUMBER(18,6)                         CUSTO ULTIMA ENTRADA FISCAL            OPERACIONAL                        —
PCLOGCUSTO  CUSTOULTENTFISCALANT  NUMBER(18,6)                CUSTO ULTIMA ENTRADA FISCAL ANTERIOR            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*