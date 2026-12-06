# 📊 Tabela: PCLOGROTINA

### Estrutura de Colunas e Restrições

     Tabela                  Coluna Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGROTINA              DATAINICIO         DATE                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA               CODROTINA  NUMBER(6,0)                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA                 CODFUNC  NUMBER(8,0)                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA               DATAFINAL         DATE                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA             EQUIPAMENTO VARCHAR2(40)                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA                 CODPROD  NUMBER(6,0)                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA               PVENDAANT NUMBER(10,2)                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA                  PVENDA NUMBER(10,2)                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA                  MARGEM  NUMBER(6,2)                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA               MARGEMANT  NUMBER(6,2)                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA               NUMREGIAO  NUMBER(4,0)                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA                 CODEPTO  NUMBER(6,0)                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA             TIPOMERCANT  VARCHAR2(6)                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA           TIPOMERCATUAL  VARCHAR2(6)                                Sem descrição            OPERACIONAL                        —
PCLOGROTINA                  QTUNIT NUMBER(18,6)                     Qtde.Unitária.            OPERACIONAL                        —
PCLOGROTINA              FATORPRECO NUMBER(20,8)                       Fator Preço.            OPERACIONAL                        —
PCLOGROTINA      PERVARIACAOPTABELA NUMBER(20,8)                 Variação de Preço.            OPERACIONAL                        —
PCLOGROTINA               QTUNITANT NUMBER(18,6)            Qtde.Unitária Anterior.            OPERACIONAL                        —
PCLOGROTINA           FATORPRECOANT NUMBER(20,8)              Fator Preço Anterior.            OPERACIONAL                        —
PCLOGROTINA   PERVARIACAOPTABELAANT NUMBER(20,8)        Variação de Preço Anterior.            OPERACIONAL                        —
PCLOGROTINA         MARGEMIDEALATAC  NUMBER(6,2)                    Margem Atacado.            OPERACIONAL                        —
PCLOGROTINA      MARGEMIDEALATACANT  NUMBER(6,2)           Margem Atacado Anterior.            OPERACIONAL                        —
PCLOGROTINA         QTMINIMAATACADO NUMBER(18,6)              Qtde. Minima Atacado.            OPERACIONAL                        —
PCLOGROTINA      QTMINIMAATACADOANT NUMBER(18,6)     Qtde. Minima Atacado Anterior.            OPERACIONAL                        —
PCLOGROTINA              QTMULTIPLA  NUMBER(6,0)                    Qtde. Multipla.            OPERACIONAL                        —
PCLOGROTINA           QTMULTIPLAANT  NUMBER(6,0)           Qtde. Multipla Anterior.            OPERACIONAL                        —
PCLOGROTINA    ACEITAPRECOREPLICADO  VARCHAR2(1)             Aceita Replicar Preço.            OPERACIONAL                        —
PCLOGROTINA ACEITAPRECOREPLICADOANT  VARCHAR2(1)    Aceita Replicar Preço Anterior.            OPERACIONAL                        —
PCLOGROTINA     PERMITEVENDAATACADO  VARCHAR2(1)          Permite Venda no Atacado.            OPERACIONAL                        —
PCLOGROTINA  PERMITEVENDAATACADOANT  VARCHAR2(1) Permite Venda no Atacado Anterior.            OPERACIONAL                        —
PCLOGROTINA             CODAUXILIAR NUMBER(16,0)          Indica o código auxiliar.            OPERACIONAL                        —
PCLOGROTINA               CODFILIAL  VARCHAR2(2)            Indica o código filial.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*