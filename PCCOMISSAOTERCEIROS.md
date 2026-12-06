# 📊 Tabela: PCCOMISSAOTERCEIROS

### Estrutura de Colunas e Restrições

             Tabela          Coluna Tipo/Tamanho                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMISSAOTERCEIROS          CODIGO NUMBER(10,0) Indica o código do registro de comissão de terceiros.    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSAOTERCEIROS      DTCADASTRO         DATE                            Indica a data de cadastro.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS CODFUNCCADASTRO  NUMBER(8,0)                   Indica o funcionário que cadastrou.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS      DTULTALTER         DATE                    Indica a data da última alteração.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS    CODFUNCALTER  NUMBER(8,0)        Indica o funcionário que fez última alteração.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS            TIPO  VARCHAR2(4)                            Indica o tipo de comissão.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS    TIPOTERCEIRO  VARCHAR2(1)                            Indica o tipo de terceiro.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS      PRIORIDADE  NUMBER(2,0)                                  Indica a prioridade.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS       CODFILIAL  VARCHAR2(2)                            Indica o código da filial.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS        DTINICIO         DATE                  Indica a data de início de vigência.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS           DTFIM         DATE                      Indica a data final de vigência.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS     CODTERCEIRO  NUMBER(8,0)                          Indica o código de terceiro.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS          CODCLI  NUMBER(6,0)                           Indica o código de cliente.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS         CODEPTO  NUMBER(6,0)                      Indica o código de departamento.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS          CODSEC  NUMBER(6,0)                             Indica o código de seção.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS         CODPROD  NUMBER(6,0)                           Indica o código do produto.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS          PERCOM  NUMBER(8,4)                      Indica o percentual da comissão.            OPERACIONAL                        —
PCCOMISSAOTERCEIROS      DTMXSALTER         DATE                                                   Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*