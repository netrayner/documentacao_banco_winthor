# 📊 Tabela: PCPREREQMATCONSUMOC

### Estrutura de Colunas e Restrições

             Tabela              Coluna Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPREREQMATCONSUMOC    NUMPREREQUISICAO  NUMBER(8,0)                                   Numero da requisicao    CHAVE PRIMÁRIA (PK)                        —
PCPREREQMATCONSUMOC           CODFILIAL  VARCHAR2(2)                               Filial da pré-requisição            OPERACIONAL                        —
PCPREREQMATCONSUMOC                DATA         DATE                                 Data da pré-requisição            OPERACIONAL                        —
PCPREREQMATCONSUMOC          CODFUNCREQ  NUMBER(8,0)                               Funcionário requisitante            OPERACIONAL                        —
PCPREREQMATCONSUMOC              MOTIVO VARCHAR2(60)                               Motivo da pré-requisição            OPERACIONAL                        —
PCPREREQMATCONSUMOC            SITUACAO  VARCHAR2(1)                             Situação da pré-requisição            OPERACIONAL                        —
PCPREREQMATCONSUMOC       NUMTRANSVENDA NUMBER(10,0)                          Número da transação de venda.            OPERACIONAL                        —
PCPREREQMATCONSUMOC IDINTEGRACAOMYFROTA          RAW                  Identifica a integração com My Frota.            OPERACIONAL                        —
PCPREREQMATCONSUMOC        PRERECORIGEM VARCHAR2(10)                                 Prerequisito original.            OPERACIONAL                        —
PCPREREQMATCONSUMOC         IDSOFITVIEW VARCHAR2(10) Indica o código da requisição de material na SofitView            OPERACIONAL                        —
PCPREREQMATCONSUMOC     STATUSAPROVACAO  VARCHAR2(2)                               Status da Pré-Requisição            OPERACIONAL                        —
PCPREREQMATCONSUMOC   RESPONSAVELSTATUS  NUMBER(8,0)                              Responável pela Aprovação            OPERACIONAL                        —
PCPREREQMATCONSUMOC          DATASTATUS         DATE           Data/ hora (SYSDATE) na gravação do servidor            OPERACIONAL                        —
PCPREREQMATCONSUMOC DTULTALTERSOFITVIEW         DATE                                      Data de alteração            OPERACIONAL                        —
PCPREREQMATCONSUMOC DTEXCLUSAOSOFITVIEW         DATE                                       Data de exclusão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*