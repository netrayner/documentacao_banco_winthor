# 📊 Tabela: PCSPEDECFREGRAS

### Estrutura de Colunas e Restrições

         Tabela    Coluna   Tipo/Tamanho                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSPEDECFREGRAS        ID    NUMBER(8,0)                                      Identificador único do registro (PK)    CHAVE PRIMÁRIA (PK)                        —
PCSPEDECFREGRAS    CODIGO         NUMBER                                                             Cód. da regra            OPERACIONAL                        —
PCSPEDECFREGRAS DESCRICAO  VARCHAR2(400)                      Descrição da conta, como "22C ¿ Licença Maternidade"            OPERACIONAL                        —
PCSPEDECFREGRAS     DTINI           DATE                                            Data de início do uso da regra            OPERACIONAL                        —
PCSPEDECFREGRAS     DTFIM           DATE                                      Data de encerramento do uso da regra            OPERACIONAL                        —
PCSPEDECFREGRAS CAMPO_REF   VARCHAR2(50)                     Campo de referência usado pelo PAV da Receita Federal            OPERACIONAL                        —
PCSPEDECFREGRAS     NIVEL    VARCHAR2(5)        Obtido dos registro da Receita Federal. Ainda não está sendo usado            OPERACIONAL                        —
PCSPEDECFREGRAS   FORMULA VARCHAR2(4000)                                           Fórmula para avaliação da conta            OPERACIONAL                        —
PCSPEDECFREGRAS  MENSAGEM  VARCHAR2(800)                  Mensagem que poderá ser exibida na validação do SPED ECF            OPERACIONAL                        —
PCSPEDECFREGRAS  REGISTRO   VARCHAR2(10) Registro do SPED ECF que pertence esta regra, como "M300", "M350", "N600"            OPERACIONAL                        —
PCSPEDECFREGRAS     CHAVE   VARCHAR2(10)                              Cód. da conta no plano de contas do SPED ECF            OPERACIONAL                        —
PCSPEDECFREGRAS       ANO    NUMBER(4,0)                                                         Ano de referência            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*