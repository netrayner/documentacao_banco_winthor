# 📊 Tabela: PCBENEFICORIGEM

### Estrutura de Colunas e Restrições

         Tabela                  Coluna Tipo/Tamanho                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBENEFICORIGEM                  NUMPED NUMBER(10,0)                                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCBENEFICORIGEM                 CODPROD  NUMBER(6,0)                                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCBENEFICORIGEM                      QT NUMBER(10,4)                                                                       Sem descrição            OPERACIONAL                        —
PCBENEFICORIGEM                   PUNIT NUMBER(18,6)                                                                       Sem descrição            OPERACIONAL                        —
PCBENEFICORIGEM              QTENTREGUE NUMBER(10,4)                                                                       Sem descrição            OPERACIONAL                        —
PCBENEFICORIGEM                 PERCIPI  NUMBER(8,4)  Contém o valor do percentual de IPI informado para o produto de origem.             OPERACIONAL                        —
PCBENEFICORIGEM                 PERCICM  NUMBER(8,4) Contém o valor do percentual de ICMS informado para o produto de origem.             OPERACIONAL                        —
PCBENEFICORIGEM                      ST NUMBER(12,6)                 Contém o valor do ST informado para o produto de origem.             OPERACIONAL                        —
PCBENEFICORIGEM                BASEICST NUMBER(12,6)         Contém o valor da base do ST informado para o produto de origem.             OPERACIONAL                        —
PCBENEFICORIGEM               SITTRIBUT  VARCHAR2(3)         Contém a situação tributária informada para o produto de origem.             OPERACIONAL                        —
PCBENEFICORIGEM               CODFISCAL  NUMBER(8,0)                                                  Indica o código fiscal.             OPERACIONAL                        —
PCBENEFICORIGEM                 QTPERDA NUMBER(14,8)                                             Quantidade perda de insumos.             OPERACIONAL                        —
PCBENEFICORIGEM CODMOTIVOICMSDESONERADO  VARCHAR2(2)                                   Código do Motivo da Desoneração do ICMS            OPERACIONAL                        —
PCBENEFICORIGEM       VLICMSDESONERACAO NUMBER(18,6)                                                  Valor do ICMS Desonerado            OPERACIONAL                        —
PCBENEFICORIGEM                 CODCEST  VARCHAR2(7)                                                                       Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*