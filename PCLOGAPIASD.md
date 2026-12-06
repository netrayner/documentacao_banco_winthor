# 📊 Tabela: PCLOGAPIASD

### Estrutura de Colunas e Restrições

     Tabela            Coluna   Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGAPIASD              DATA           DATE                                      Data do log            OPERACIONAL                        —
PCLOGAPIASD            VERSAO  VARCHAR2(100)                                    Versão da API            OPERACIONAL                        —
PCLOGAPIASD          ARTEFATO  VARCHAR2(400)                                 Nome do Artefato            OPERACIONAL                        —
PCLOGAPIASD            METODO  VARCHAR2(200)                                 Método executado            OPERACIONAL                        —
PCLOGAPIASD    PARAMETROS_URL VARCHAR2(1000)                    Parâmetros recebidos pela URL            OPERACIONAL                        —
PCLOGAPIASD  PARAMETROS_CORPO VARCHAR2(1000)                    Parâmetros recebidos no Corpo            OPERACIONAL                        —
PCLOGAPIASD          SITUACAO  VARCHAR2(100)                        Situação de processamento            OPERACIONAL                        —
PCLOGAPIASD         DESCRICAO VARCHAR2(1000)                                        Descrição            OPERACIONAL                        —
PCLOGAPIASD           TIPOLOG    VARCHAR2(1)                               Tipo de Log (I, E)            OPERACIONAL                        —
PCLOGAPIASD TIPOIDENTIFICADOR  VARCHAR2(100) Tipo de identifcação. Ex: PCNFSAID.NUMTRANSVENDA            OPERACIONAL                        —
PCLOGAPIASD     IDENTIFICADOR   NUMBER(22,0)             Número do Identificador. Ex: 1000000            OPERACIONAL                        —
PCLOGAPIASD         SEQUENCIA   NUMBER(22,0)                                Número Sequencial            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*