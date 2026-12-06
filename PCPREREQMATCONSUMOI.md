# 📊 Tabela: PCPREREQMATCONSUMOI

### Estrutura de Colunas e Restrições

             Tabela              Coluna Tipo/Tamanho                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPREREQMATCONSUMOI    NUMPREREQUISICAO  NUMBER(8,0)                                  Número da requisição relacionada            OPERACIONAL                        —
PCPREREQMATCONSUMOI             CODPROD  NUMBER(6,0)                                                 Código do produto            OPERACIONAL                        —
PCPREREQMATCONSUMOI                  QT NUMBER(20,6)                                            Quantidade requisitada            OPERACIONAL                        —
PCPREREQMATCONSUMOI             NUMLOTE VARCHAR2(15)                                                    Número do lote            OPERACIONAL                        —
PCPREREQMATCONSUMOI             CODOPER  VARCHAR2(2)                                                Código da operação            OPERACIONAL                        —
PCPREREQMATCONSUMOI         QTREQORIGEM NUMBER(20,6) Sempre ficará a quantidade que foi requisitada pela primeira vez.            OPERACIONAL                        —
PCPREREQMATCONSUMOI       NUMTRANSVENDA NUMBER(10,0)                                              Número de transação.            OPERACIONAL                        —
PCPREREQMATCONSUMOI IDINTEGRACAOMYFROTA          RAW                                                               Sem descrição            OPERACIONAL                        —
PCPREREQMATCONSUMOI         IDSOFITVIEW VARCHAR2(10)            Indica o código da requisição de material na SofitView            OPERACIONAL                        —
PCPREREQMATCONSUMOI         CODDEPOSITO NUMBER(10,0)       Código do depósito onde o estoque esta armazenado na filial            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*