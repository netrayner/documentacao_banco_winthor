# 📊 Tabela: PCBENEFICFISCALCREDPRES

### Estrutura de Colunas e Restrições

                 Tabela                Coluna   Tipo/Tamanho                                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBENEFICFISCALCREDPRES    CODBENEFICIOFISCAL   VARCHAR2(10)                                             Código do Benefício Fiscal            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES                 CODST    NUMBER(4,0)                                 Código da figura tributária rotina 514            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES            ALIQICMSNF VARCHAR2(1000)                                                    Alíquota ICMS da NF            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES     ALIQCREDPRESUMIDO   NUMBER(12,4)                                             Alíquota Crédito Presumido            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES       FORMULACREDPRES  VARCHAR2(200)                     Código do cadastro de Formula do Crédito Presumido            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES          ORIGMERCTRIB   VARCHAR2(20)                                                   Origem da Mercadoria            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES             SITTRIBUT VARCHAR2(1000)                                                    Situação Tributária            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES             CODFISCAL VARCHAR2(1000)                       Código Fiscal de Operações e de Prestações(CFOP)            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES           TIPOEMPRESA    VARCHAR2(4)                                                           Tipo Empresa            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES            TIPOPESSOA    VARCHAR2(1)                                                            Tipo Pessoa            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES CONTRIBUINTECONSFINAL    VARCHAR2(1)                                          Contribuinte Consumidor Final            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES                   NCM VARCHAR2(1000)                                         Nomenclatura Comum do Mercosul            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES            DTCADASTRO           DATE                                                       Data de Cadastro            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES        CCREDPRESUMIDO   VARCHAR2(10) Código de Benefício Fiscal de Crédito Presumido na UF aplicado ao item            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES      DESCONSIDERARNCM    VARCHAR2(1)                                                      Desconsiderar NCM            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES     DESCONSIDERARCFOP    VARCHAR2(1)                                                     Desconsiderar CFOP            OPERACIONAL                        —
PCBENEFICFISCALCREDPRES                IDPRES   NUMBER(10,0)                                                   ID Crédito Presumido    CHAVE PRIMÁRIA (PK)                        —
PCBENEFICFISCALCREDPRES             DESCRICAO  VARCHAR2(100)                               Descrição da Figura do Crédito Presumido            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*