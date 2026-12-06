# 📊 Tabela: PCSUGESTAOREPOSICAOMEDITE

### Estrutura de Colunas e Restrições

                   Tabela                      Coluna   Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUGESTAOREPOSICAOMEDITE              NUMSUGESTAOREP   NUMBER(12,0)                      Número da Sugestão    CHAVE PRIMÁRIA (PK)                        —
PCSUGESTAOREPOSICAOMEDITE                 CODFILIAL_O    VARCHAR2(2)                     Código Filia Origem    CHAVE PRIMÁRIA (PK)                        —
PCSUGESTAOREPOSICAOMEDITE                   CODPROD_O    NUMBER(6,0)                   Código Produto Origem    CHAVE PRIMÁRIA (PK)                        —
PCSUGESTAOREPOSICAOMEDITE                 CODFILIAL_D    VARCHAR2(2)                   Código Filial Destino    CHAVE PRIMÁRIA (PK)                        —
PCSUGESTAOREPOSICAOMEDITE                   CODPROD_D    NUMBER(6,0)                  Código Produto Destino    CHAVE PRIMÁRIA (PK)                        —
PCSUGESTAOREPOSICAOMEDITE                  CODMARCA_O    NUMBER(8,0)                     Código Marca Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                  QTUNITCX_O   NUMBER(22,6)             Qtde. Unidades Caixa Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                   QTD_EST_O   NUMBER(22,8)                          Estoque Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE              QTD_SUGERIDA_O   NUMBER(22,6)                   Qtde. Sugerida Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE            QTD_TRANSFERIR_O   NUMBER(22,6)                 Qtde. Transferir Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                PRIORIDADE_D    NUMBER(6,0)                 Prioridade de Reposição            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE              TIPOSUGESTAO_D    VARCHAR2(2)                Tipo de Sugestão Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE          DESCTIPOSUGESTAO_D   VARCHAR2(40)             Descrição Tipo Sug. Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                ESTOQUEMIN_D   NUMBER(22,8)                  Estoque Minimo Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                ESTOQUEMAX_D   NUMBER(22,8)                  Estoque Máximo Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                  QTESTGER_D   NUMBER(22,8)               Estoque Gerencial Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                  QTPEDIDA_D   NUMBER(22,6)                  Qtde. Pendente Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE              QTD_TRANSITO_D   NUMBER(22,6)                Estoque Trânsito Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE         QTD_BLOQSEMAVARIA_D   NUMBER(22,6)           Qt. Bloqueda sem Avaria Dest.            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                    CLASSE_D    VARCHAR2(1)                   Classe de Venda Dest.            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                       PMC_D   NUMBER(22,6)                             PMC Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE               CUSTOULTENT_D   NUMBER(22,6)                Custo Ult. Entrada Dest.            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                    PVENDA_D   NUMBER(22,6)                     Preço Venda Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE            SUG_FRACIONADA_D   NUMBER(22,6)             Sugestão Fracionada Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                  QTUNITCX_D   NUMBER(22,6)            Qtde. Unidades Caixa Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE             PERCARREDONDA_D   NUMBER(10,2)         Percentual Arredondamento Dest.            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE              QTD_SUGERIDA_D   NUMBER(22,6)                  Qtde. Sugerida Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE            QTD_TRANSFERIR_D   NUMBER(22,6)                Qtde. Transferir Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE            VLR_TRANSFERIR_D   NUMBER(22,6)                Valor Transferir Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                   CODEQUIPE    VARCHAR2(4)                        Código da Equipe            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                CODCATEGORIA    NUMBER(6,0)                          Cód. Categoria            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                      CODSEC    NUMBER(6,0)                              Cód. Seção            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                     CODEPTO    NUMBER(6,0)                             Cód. Depto.            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                   CODFORNEC    NUMBER(6,0)                         Cód. Fornecedor            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                   EMBALAGEM   VARCHAR2(12)                               Embalagem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                     UNIDADE    VARCHAR2(2)                           Unidade Venda            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                  TRIBUTACAO    VARCHAR2(1)                         Flag Tributação            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                       CODST    NUMBER(4,0)                       Código Tributação            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                 QTVENDMES_D   NUMBER(16,3)                 Qtde. Venda Mês Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                QTVENDMES1_D   NUMBER(16,3)               Qtde. Venda Mês 1 Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                QTVENDMES2_D   NUMBER(16,3)               Qtde. Venda Mês 2 Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                QTVENDMES3_D   NUMBER(16,3)               Qtde. Venda Mês 3 Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                QTPENDENTE_D   NUMBER(16,3)                  Qtde. Pendente Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                    CODFAB_O   VARCHAR2(30)                   Código Fábrica Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                    CODFAB_D   VARCHAR2(30)                  Código Fábrica Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE               CODAUXILIAR_O   NUMBER(20,0)                              EAN Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE               CODAUXILIAR_D   NUMBER(20,0)                             EAN Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                     QUEBRA1   VARCHAR2(20)                Valor da primeira quebra            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                     QUEBRA2   VARCHAR2(20)                 Valor da segunda quebra            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                     QUEBRA3   VARCHAR2(20)                Valor da terceira quebra            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                     QUEBRA4   VARCHAR2(20)                  Valor da quarta quebra            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                      NUMPED   NUMBER(11,0)                           Pedido Gerado            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                       QTPED   NUMBER(22,6)                     Qtde. Pedido Gerado            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                  QTFALTAPED   NUMBER(22,6)                      Qtde. Falta Pedido            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                      CODCLI    NUMBER(6,0)                       Código do Cliente            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                 QTGIRODIA_D   NUMBER(16,3)                      Giro Prod. Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                 QTDIASREP_D    NUMBER(9,0)                 Cobertura Prod. Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE   DESCCONSIDERAESTPENDSUG_D    VARCHAR2(3)        Flag Desconsiderar Est. Pendente            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE              PRAZOENTREGA_O    NUMBER(4,0)                    Prazo Entrega Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE             PERCARREDONDA_O   NUMBER(10,2)        Percentual Arredondamento Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE       CXFORNEC_TRANSFERIR_O   NUMBER(22,6)              Caixas para Transf. Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE            TIPO_SUG_LOJA_CD    VARCHAR2(1)                Tipo Sugestão Loja ou CD            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE      TIPO_SUG_COMPRA_TRANSF    VARCHAR2(1)         Tipo Sugestão Compra ou Transf.            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE DESC_TIPO_SUG_COMPRA_TRANSF   VARCHAR2(15)   Descrição Tipo Sug. Compra ou Transf.            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE         CODFORNECPRIORIDADE    NUMBER(6,0)              Cód. Fornecedor Prioridade            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE    CODDESC_FORNECPRIORIDADE   VARCHAR2(60)            Descrição Fornec. Prioridade            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                 NUMSUGESTAO   NUMBER(10,0)                      Sugestão de Compra            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE               QTSUGCOMPRA_D   NUMBER(22,6)               Qtde. Sug. Compra Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                  QTIMPORT_D   NUMBER(22,6)                Qtde. Importação Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE        EMB_POR_FORNECEDOR_O    VARCHAR2(1)                Flag Emb. Fornec. Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE              PRECO_TRANSF_O   NUMBER(22,6)                    Preço Transf. Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE          OBSERVACAOREJEICAO  VARCHAR2(240)                     Observação Rejeição            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                    PRECOPED   NUMBER(22,6)                            Preço Pedido            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE          CODPROD_TRANSITO_O    NUMBER(6,0)              Cód. Prod. Trânsito Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                 INTEGRADORA    NUMBER(6,0)                   Código da Integradora            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                 QTOPERLOG_D   NUMBER(22,6)         Qtde. Operador Logístico Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                 QTOPERLOG_O   NUMBER(22,6)        Qtde. Operador Logístico Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE             NOMEINTEGRADORA   VARCHAR2(60)                        Nome Integradora            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE        INTEGRADORAESPELHONF    NUMBER(6,0)           Código Integradora Espelho NF            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE    NOMEINTEGRADORAESPELHONF   VARCHAR2(60)             Nome Integradora Espelho NF            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                 INFOQUEBRAS  VARCHAR2(100)                 Informações das quebras            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE           CODFILIALRETIRA_O    VARCHAR2(2)                 Código da Filial Retira            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                    ESTMIN_O   NUMBER(22,8)                 Estoque Minimo da PCEST            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                ESTOQUEMIN_O   NUMBER(22,8)          Estoque Minimo da PCPRODFILIAL            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE             ESTOQUEMINSUG_O   NUMBER(22,8)     Estoque Minimo Aplicado na Sugestao            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE                     FORMULA    VARCHAR2(1)                   Se existe Formuma S/N            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE       FORMULA_QT_SUGERIDA_D VARCHAR2(4000)                        Formula aplicada            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE             TIPOCUSTOTRANSF    VARCHAR2(2)                Tipo Custo Transferencia            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDITE       QTCANCESTOQUEMINSUG_O   NUMBER(22,8) Qtde Cancelada por estoque insuficiente            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*