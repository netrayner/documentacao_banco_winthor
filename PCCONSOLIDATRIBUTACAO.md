# 📊 Tabela: PCCONSOLIDATRIBUTACAO

### Estrutura de Colunas e Restrições

               Tabela               Coluna   Tipo/Tamanho                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONSOLIDATRIBUTACAO                CODST    NUMBER(4,0)                                                 Figura tributária    CHAVE PRIMÁRIA (PK)                   PCTRIBUT
PCCONSOLIDATRIBUTACAO         PERCALIQUOTA    NUMBER(8,4)                                            Percentual de aliquota            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO        PERCTRIBUTADO    NUMBER(8,4)                                              Percentual tributado            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO           PERCISENTO    NUMBER(8,4)                                                 Percentual Isento            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO            PERCOUTRO    NUMBER(8,4)                                        Percentual outras despesas            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO        REDUCAOBASEST    VARCHAR2(1)                                                  Reduz base de ST            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO    PERCACRESCBENFFIS    NUMBER(3,0)                             Percentual acréscimo beneficio fiscal            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO            SITTRIBUT    NUMBER(3,0)                                               Situação tributária            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO            CODFISCAL    NUMBER(8,0)                                              Código Fiscal - CFOP            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO             UFORIGEM    VARCHAR2(2)                                                  Estado de origem    CHAVE PRIMÁRIA (PK)                        —
PCCONSOLIDATRIBUTACAO            UFDESTINO    VARCHAR2(2)                                                 Estado de destino    CHAVE PRIMÁRIA (PK)                        —
PCCONSOLIDATRIBUTACAO   CODBENEFICIOFISCAL VARCHAR2(4000)                                        Código do beneficio fiscal            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO        CALCICMSDESON    VARCHAR2(1)                                          Calcula ICMS desoneração            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO      PERCDESONERACAO    NUMBER(8,4)                                         Percentual de desoneração            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO CODMOTIVODESONERACAO    NUMBER(4,0)                                         Código Motivo desoneração            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO            DTALTERC5   TIMESTAMP(6)                                                 Data de alteração            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO            NUMREGIAO    NUMBER(4,0)                                                  Numero da regiao    CHAVE PRIMÁRIA (PK)                        —
PCCONSOLIDATRIBUTACAO                 CFOP    NUMBER(8,0)                                                     Código fiscal            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO          CFOPEXTERNO    NUMBER(8,0)                                             Código Fiscal externo            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO            ALIQICMS1   NUMBER(12,4)                                                  Aliquota de icms            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO            ALIQICMS2   NUMBER(12,4)                                                     Aliquota ICMS            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO            CODICMTAB   NUMBER(12,4)                                                       Codigo ICMS            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO      PERCALIQFCPICMS   NUMBER(18,6)                           Aliquota do fundo de combate a pobreza.            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO    PERDESCICMISENCAO    NUMBER(8,4)                                 Percentual desconto ICMS iserncao            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO      CODOBSERVACAOC5    NUMBER(6,0) Vinculo entre a tributação e as tabelas de integraçao da Consinco            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO       TIPOTRIBUTACAO    VARCHAR2(2)                   Tipo da tributação - U : por UF; R : por Região            OPERACIONAL                        —
PCCONSOLIDATRIBUTACAO          SITTRIBUTSN    VARCHAR2(3)       CST de Simples Nacional, recebe o campo SITTRIBUTSIMPLESNAC            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*