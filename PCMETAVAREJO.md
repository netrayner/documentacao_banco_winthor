# 📊 Tabela: PCMETAVAREJO

### Estrutura de Colunas e Restrições

      Tabela          Coluna Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMETAVAREJO          CODIGO  NUMBER(8,0)                                         CÓDIGO DA META    CHAVE PRIMÁRIA (PK)                        —
PCMETAVAREJO       CODFILIAL  VARCHAR2(2)                                       CÓDIGO DA FILIAL            OPERACIONAL                        —
PCMETAVAREJO        TIPOMETA  VARCHAR2(2)                                           TIPO DA META            OPERACIONAL                        —
PCMETAVAREJO        DTINICIO         DATE                                   DATA INICIAL DA META            OPERACIONAL                        —
PCMETAVAREJO           DTFIM         DATE                                     DATA FINAL DA META            OPERACIONAL                        —
PCMETAVAREJO          COLUNA VARCHAR2(32)                            COLUNA DE ALTERAÇÃO DA META            OPERACIONAL                        —
PCMETAVAREJO        FAIXAINI NUMBER(12,4)                         FAIXA DE VALOR INICIAL DA META            OPERACIONAL                        —
PCMETAVAREJO        FAIXAFIM NUMBER(12,4)                           FAIXA DE VALOR FINAL DA META            OPERACIONAL                        —
PCMETAVAREJO        QTPONTOS  NUMBER(8,2)                           QUANTIDADE DE PONTOS DA META            OPERACIONAL                        —
PCMETAVAREJO      TIPOPREMIO  VARCHAR2(2)                                 TIPO DO PREMIO DA META            OPERACIONAL                        —
PCMETAVAREJO         CODIGO2  NUMBER(8,0)                              CÓDIGO SECUNDARIO DA META            OPERACIONAL                        —
PCMETAVAREJO CODFUNCCADASTRO  NUMBER(8,0)                       CÓDIGO FUNCIONÁRIO QUE CADASTROU            OPERACIONAL                        —
PCMETAVAREJO      DTCADASTRO         DATE                                  DATA CADASTRO DA META            OPERACIONAL                        —
PCMETAVAREJO   CODFUNCULTALT  NUMBER(8,0)                         CÓDIGO FUNCIONÁRIO QUE ALTEROU            OPERACIONAL                        —
PCMETAVAREJO        DTULTALT         DATE                               DATA DA ULTIMA ALTERAÇÃO            OPERACIONAL                        —
PCMETAVAREJO CODFUNCEXCLUSAO  NUMBER(8,0)                      CÓDIGO DO FUNCIONÁRIO DA EXCLUSÃO            OPERACIONAL                        —
PCMETAVAREJO      DTEXCLUSAO         DATE                                       DATA DA EXCLUSÃO            OPERACIONAL                        —
PCMETAVAREJO         CODIGO3  NUMBER(8,0)                                           Código Seçao            OPERACIONAL                        —
PCMETAVAREJO         CODIGO4  NUMBER(8,0)                                       Código Categoria            OPERACIONAL                        —
PCMETAVAREJO         CODIGO5  NUMBER(8,0)                                   Código Sub Categoria            OPERACIONAL                        —
PCMETAVAREJO         CODIGO6  NUMBER(8,0)                                 Código da Subcategoria            OPERACIONAL                        —
PCMETAVAREJO         CODEPTO  NUMBER(8,0)                                    Código departamento            OPERACIONAL                        —
PCMETAVAREJO        CODSECAO  NUMBER(8,0)                                           Código seção            OPERACIONAL                        —
PCMETAVAREJO    CODCATEGORIA  NUMBER(8,0)                                       Código categoria            OPERACIONAL                        —
PCMETAVAREJO CODSUBCATEGORIA  NUMBER(8,0)                                    Código subcategoria            OPERACIONAL                        —
PCMETAVAREJO       TPPERIODO  VARCHAR2(2)                       Tipo de periodo base selecionado            OPERACIONAL                        —
PCMETAVAREJO          DTBASE         DATE                                    Data base informada            OPERACIONAL                        —
PCMETAVAREJO         MESORIG  NUMBER(2,0)                                     Mês base informado            OPERACIONAL                        —
PCMETAVAREJO         ANOORIG  NUMBER(4,0)                                     Ano base informado            OPERACIONAL                        —
PCMETAVAREJO          DTMETA         DATE                             Data planejada para a meta            OPERACIONAL                        —
PCMETAVAREJO         MESMETA  NUMBER(2,0)                              Mês planejado para a meta            OPERACIONAL                        —
PCMETAVAREJO         ANOMETA  NUMBER(4,0)                              Ano Planejado para a meta            OPERACIONAL                        —
PCMETAVAREJO   PERCACRESCIMO NUMBER(12,4) Percentual de acréscimo informado para cálcular a meta            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*