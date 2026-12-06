# 📊 Tabela: PCCSTFRETEFOB

### Estrutura de Colunas e Restrições

       Tabela                       Coluna Tipo/Tamanho                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCSTFRETEFOB                         TIPO  NUMBER(1,0)                                         1 - ICMS , 2 - PISCOFINS            OPERACIONAL                        —
PCCSTFRETEFOB                    CODFILIAL  VARCHAR2(2)                                                 Código da Filial            OPERACIONAL                        —
PCCSTFRETEFOB                    CODFORNEC  NUMBER(6,0)                                             Código do Fornecedor            OPERACIONAL                        —
PCCSTFRETEFOB        CODCSTPISCOFINSTRANSP  NUMBER(3,0)                             Codigo CST PIS/COFINS Transportadora            OPERACIONAL                        —
PCCSTFRETEFOB       CODCSTPISCOFINSPRODUTO  NUMBER(3,0)                      Codigo CST PIS/COFINS Tributação de entrada            OPERACIONAL                        —
PCCSTFRETEFOB             CODCSTICMSTRANSP  VARCHAR2(3)                                   Codigo CST ICMS Transportadora            OPERACIONAL                        —
PCCSTFRETEFOB            CODCSTICMSPRODUTO  VARCHAR2(3)                            Codigo CST ICMS Tributação de entrada            OPERACIONAL                        —
PCCSTFRETEFOB                       PERPIS NUMBER(12,4)                                                Percentual de PIS            OPERACIONAL                        —
PCCSTFRETEFOB                    PERCOFINS NUMBER(12,4)                                             Percentual de COFINS            OPERACIONAL                        —
PCCSTFRETEFOB              GERABASESEMALIQ  VARCHAR2(1)                               Gera Base de PIS/COFINS s/Alíquota            OPERACIONAL                        —
PCCSTFRETEFOB                     PERCICMS NUMBER(12,4)                                               Percentual de ICMS            OPERACIONAL                        —
PCCSTFRETEFOB             PERCREDICMSCUSTO NUMBER(12,4)                                 Percentual de ICMS p/ Calc.Custo            OPERACIONAL                        —
PCCSTFRETEFOB                         CFOP NUMBER(10,0)                                    CFOP do Conhecimento de Frete            OPERACIONAL                        —
PCCSTFRETEFOB      CONSPEDAGIOICMSFRETEFOB  VARCHAR2(1)                             Cons. Pedágio na Base ICMS frete FOB            OPERACIONAL                        —
PCCSTFRETEFOB CONSPEDAGIOPISCOFINSFRETEFOB  VARCHAR2(1)                       Cons. Pedágio na Base PIS/COFINS frete FOB            OPERACIONAL                        —
PCCSTFRETEFOB                  PERCICMSRED NUMBER(18,6)                                    Percentual de Redução de ICMS            OPERACIONAL                        —
PCCSTFRETEFOB                        PAUTA NUMBER(18,6)                                           Valor de pauta do ICMS            OPERACIONAL                        —
PCCSTFRETEFOB    PERCREDBASEPISCOFINSFRETE NUMBER(12,4)    Percentual de redução da base para o calculo pis/cofins Frete            OPERACIONAL                        —
PCCSTFRETEFOB          CODEXCECAOPISCOFINS  NUMBER(6,0) Código de exceção de PIS/COFINS de tributação por transportadora            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*