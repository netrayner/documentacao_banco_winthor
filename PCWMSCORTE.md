# 📊 Tabela: PCWMSCORTE

### Estrutura de Colunas e Restrições

    Tabela       Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWMSCORTE         DATA         DATE                            Data atual do Registro            OPERACIONAL                        —
PCWMSCORTE    CODFILIAL  VARCHAR2(2)                                   Filial de Corte            OPERACIONAL                        —
PCWMSCORTE  NUMTRANSWMS NUMBER(10,0)                                   Registro do WMS            OPERACIONAL                        —
PCWMSCORTE       NUMCAR NUMBER(10,0)                         Carregamento do Pedido(s)            OPERACIONAL                        —
PCWMSCORTE       NUMPED NUMBER(10,0)                                  Numero do Pedido            OPERACIONAL                        —
PCWMSCORTE        NUMOS NUMBER(12,0)                                      Numero da OS            OPERACIONAL                        —
PCWMSCORTE       TIPOOS  NUMBER(3,0)                        Tipo de OS definida na 528            OPERACIONAL                        —
PCWMSCORTE    NUMPALETE  NUMBER(6,0)                      Palete que foi feito o corte            OPERACIONAL                        —
PCWMSCORTE  CODENDERECO NUMBER(10,0)                                Endereço do Palete            OPERACIONAL                        —
PCWMSCORTE      CODPROD  NUMBER(6,0)                                 Codigo do Produto            OPERACIONAL                        —
PCWMSCORTE    QTCORTADA NUMBER(20,8)                                        Qt Cortada            OPERACIONAL                        —
PCWMSCORTE           QT NUMBER(20,8)                                      Qt do Pedido            OPERACIONAL                        —
PCWMSCORTE    CODFUNCOS  NUMBER(8,0)                            Funcionario Conferente            OPERACIONAL                        —
PCWMSCORTE CODFUNCCORTE  NUMBER(8,0)                              Funcionario de Corte            OPERACIONAL                        —
PCWMSCORTE    CODMOTIVO  NUMBER(6,0)                                   Motivo do Corte            OPERACIONAL                        —
PCWMSCORTE    CODROTINA  NUMBER(8,0)                               Rotina que efetivou            OPERACIONAL                        —
PCWMSCORTE      CODOPER      CHAR(1) Indica qual é a operação associada com o registro            OPERACIONAL                        —
PCWMSCORTE    TIPOCORTE      CHAR(1)                                        Tipo Corte            OPERACIONAL                        —
PCWMSCORTE      NUMLOTE VARCHAR2(15)                            Número do lote cortado            OPERACIONAL                        —
PCWMSCORTE          OBS VARCHAR2(30)                               Observacao do corte            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*