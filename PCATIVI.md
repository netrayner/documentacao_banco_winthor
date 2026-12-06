# 📊 Tabela: PCATIVI

### Estrutura de Colunas e Restrições

 Tabela            Coluna Tipo/Tamanho                                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCATIVI           CODATIV  NUMBER(6,0)                                                    Código atividade.    CHAVE PRIMÁRIA (PK)                        —
PCATIVI              RAMO VARCHAR2(40)                                                                Ramo.            OPERACIONAL                        —
PCATIVI          PERCDESC  NUMBER(5,2)                                              Percentual de desconto.            OPERACIONAL                        —
PCATIVI             CODCP  VARCHAR2(6)                                                           Código CP.            OPERACIONAL                        —
PCATIVI CODCATEGORIAKRAFT  NUMBER(2,0)                                              Código categoria KRAFT.            OPERACIONAL                        —
PCATIVI     CODRAMONESTLE  NUMBER(6,0)                                                  Código ramo Nestle.            OPERACIONAL                        —
PCATIVI CODCATEGORIABAUDU VARCHAR2(10)                                              Código Categoria BAUDU.            OPERACIONAL                        —
PCATIVI        ATACADISTA  VARCHAR2(1) Campo para identificação se o ramo de atividade é atacadista ou não.            OPERACIONAL                        —
PCATIVI               COR VARCHAR2(30)                                                                 Cor.            OPERACIONAL                        —
PCATIVI      CODATIVPRINC  NUMBER(6,0)                     Indica o código do ramo de atividade principal..            OPERACIONAL                        —
PCATIVI    PERCREDALIQIPI NUMBER(18,6)                             Percentual de Redução da Alíquota de IPI            OPERACIONAL                        —
PCATIVI         CALCULAST  VARCHAR2(1)            Define se irá calcular ST ou não para o ramo de atividade            OPERACIONAL                        —
PCATIVI     CATVAREJODORI  VARCHAR2(5)                         Categoria do varejo para integração com DORI            OPERACIONAL                        —
PCATIVI        DTMXSALTER         DATE                                                                  Sem descrição            OPERACIONAL                        —
PCATIVI     DATAALTERACAO         DATE                      Indica a última vez que a tabela foi modificada            OPERACIONAL                        —
PCATIVI      DATACADASTRO         DATE                                            Indica a data de cadastro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*