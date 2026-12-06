# 📊 Tabela: PCPRACA

### Estrutura de Colunas e Restrições

 Tabela            Coluna  Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRACA          CODPRACA   NUMBER(4,0)                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRACA             PRACA  VARCHAR2(25)                                            Sem descrição            OPERACIONAL                        —
PCPRACA         NUMREGIAO   NUMBER(4,0)                                            Sem descrição            OPERACIONAL                        —
PCPRACA              ROTA   NUMBER(4,0)                                            Sem descrição            OPERACIONAL                        —
PCPRACA           SEQROTA   NUMBER(4,0)                                            Sem descrição            OPERACIONAL                        —
PCPRACA         POPULACAO  NUMBER(14,0)                                            Sem descrição            OPERACIONAL                        —
PCPRACA  PERFRETEPROGRESS   NUMBER(8,4)                                            Sem descrição            OPERACIONAL                        —
PCPRACA      CODPRACAORIG   NUMBER(6,0)                                            Sem descrição            OPERACIONAL                        —
PCPRACA         DISTANCIA  NUMBER(12,2)                                            Sem descrição            OPERACIONAL                        —
PCPRACA      VLPAUTAFRETE  NUMBER(12,2)                                            Sem descrição            OPERACIONAL                        —
PCPRACA     CODPRACAORIG2   NUMBER(6,0)                                            Sem descrição            OPERACIONAL                        —
PCPRACA     CODPRACAORIG3   NUMBER(6,0)                                            Sem descrição            OPERACIONAL                        —
PCPRACA     CODPRACAORIG4   NUMBER(6,0)                                            Sem descrição            OPERACIONAL                        —
PCPRACA          CODMUNIC   NUMBER(8,0)                                            Sem descrição            OPERACIONAL                        —
PCPRACA          SITUACAO   VARCHAR2(1)                                            Sem descrição            OPERACIONAL                        —
PCPRACA        NUMREGIAO2   NUMBER(4,0)                                            Sem descrição            OPERACIONAL                        —
PCPRACA        DTCADASTRO          DATE  Data em que foi efetuado o cadastro da praça.            OPERACIONAL                        —
PCPRACA        CEPINICIAL   VARCHAR2(9)                Código do CEP Inicial da Praça.            OPERACIONAL                        —
PCPRACA          CEPFINAL   VARCHAR2(9)                  Código do CEP Final da Praça.            OPERACIONAL                        —
PCPRACA PRIORIDADEENTREGA   VARCHAR2(1)     Prioridade de entrega de pedidos na praça.            OPERACIONAL                        —
PCPRACA         TIPOPRACA   VARCHAR2(1)         Tipo de Praça F ou P - Frete ou Praça.            OPERACIONAL                        —
PCPRACA               OBS VARCHAR2(300) Indica as obsevações para o cadastro de praça.            OPERACIONAL                        —
PCPRACA CODPRACAPRINCIPAL   NUMBER(4,0)            Indica o código da praça principal.            OPERACIONAL                        —
PCPRACA       VLMINCARREG  NUMBER(12,2)                     Vl. Mínimo Montagem Carga.            OPERACIONAL                        —
PCPRACA     PERCMINCARREG  NUMBER(10,2)              Variação do valor minimo de carga            OPERACIONAL                        —
PCPRACA        DTMXSALTER          DATE                                            Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*