# 📊 Tabela: PCPOLITICADESCVALOR

### Estrutura de Colunas e Restrições

             Tabela          Coluna Tipo/Tamanho                                                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPOLITICADESCVALOR CODPOLITICADESC NUMBER(10,0)                                  Código da Política de Desconto por Valor de Pedido.    CHAVE PRIMÁRIA (PK)                        —
PCPOLITICADESCVALOR       CODFILIAL  VARCHAR2(2)                                                         Código da Filial (opcional).            OPERACIONAL                        —
PCPOLITICADESCVALOR       NUMREGIAO  NUMBER(4,0)                                                         Número da Região (opcional).            OPERACIONAL                        —
PCPOLITICADESCVALOR        DTINICIO         DATE                                    Data de Início do Período de Vigência (opcional).            OPERACIONAL                        —
PCPOLITICADESCVALOR           DTFIM         DATE                                        Data Final do Período de Vigência (opcional).            OPERACIONAL                        —
PCPOLITICADESCVALOR         CODEPTO  NUMBER(6,0)                                                              Código do Departamento.            OPERACIONAL                        —
PCPOLITICADESCVALOR          CODSEC  NUMBER(6,0)                                                                     Código da Seção.            OPERACIONAL                        —
PCPOLITICADESCVALOR      VLMINVENDA NUMBER(14,2)                                                  Valor mínimo de venda para a faixa.            OPERACIONAL                        —
PCPOLITICADESCVALOR      VLMAXVENDA NUMBER(14,2)                                                  Valor máximo de venda para a faixa.            OPERACIONAL                        —
PCPOLITICADESCVALOR         PERDESC  NUMBER(8,2)                                                              Percentual de Desconto.            OPERACIONAL                        —
PCPOLITICADESCVALOR CODFUNCCADASTRO  NUMBER(8,0) Código do funcionário que criou a faixa da política de desconto por valor de pedido.            OPERACIONAL                        —
PCPOLITICADESCVALOR      DTCADASTRO         DATE                                        Data de criação da Faixa: gravar data e hora.            OPERACIONAL                        —
PCPOLITICADESCVALOR CODFUNCULTALTER  NUMBER(8,0) Código do último funcionário que alterou a política de desconto por valor de pedido.            OPERACIONAL                        —
PCPOLITICADESCVALOR      DTULTALTER         DATE                Data da última alteração na política de desconto por valor de pedido.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*