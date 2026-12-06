# 📊 Tabela: PCPARCELDEPTO

### Estrutura de Colunas e Restrições

       Tabela            Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPARCELDEPTO         CODPARCEL  NUMBER(6,0)                            Sequêncial do registro    CHAVE PRIMÁRIA (PK)                        —
PCPARCELDEPTO         CODFILIAL  VARCHAR2(2)                                  Código da Filial            OPERACIONAL                        —
PCPARCELDEPTO          CODDEPTO  NUMBER(6,0)                            Código do Departamento            OPERACIONAL                        —
PCPARCELDEPTO            CODSEC  NUMBER(6,0)                                   Código da Seção            OPERACIONAL                        —
PCPARCELDEPTO      CODCATEGORIA  NUMBER(6,0)                               Código da Categoria            OPERACIONAL                        —
PCPARCELDEPTO   CODSUBCATEGORIA  NUMBER(6,0)                            Código da Subcategoria            OPERACIONAL                        —
PCPARCELDEPTO           CODPROD  NUMBER(6,0)                                 Código do produto            OPERACIONAL                        —
PCPARCELDEPTO      VLMINPARCELA  NUMBER(6,2)                          Valor mínimo da parcela             OPERACIONAL                        —
PCPARCELDEPTO      QTMAXPARCELA  NUMBER(4,0)                     Quantidade Máxima de Parcelas            OPERACIONAL                        —
PCPARCELDEPTO        VENCIMENTO  NUMBER(4,0)                Quantidade de Dias para vencimento            OPERACIONAL                        —
PCPARCELDEPTO        USADIAFIXO  VARCHAR2(1)                             Usar Dia Fixo (S / N)            OPERACIONAL                        —
PCPARCELDEPTO           DIAFIXO  NUMBER(2,0)                                          Dia Fixo            OPERACIONAL                        —
PCPARCELDEPTO          PERTXFIN  NUMBER(8,4)                      Valor de acréscimo/ desconto            OPERACIONAL                        —
PCPARCELDEPTO           TXJUROS  NUMBER(4,2)                            Valor da taxa de juros            OPERACIONAL                        —
PCPARCELDEPTO            STATUS  VARCHAR2(1)                                     Status(A / I)            OPERACIONAL                        —
PCPARCELDEPTO CODFUNCINATIVACAO  NUMBER(6,0) Código do Funcionário Responsável pela Inativação            OPERACIONAL                        —
PCPARCELDEPTO      DTINATIVACAO         DATE                                Data de Inativação            OPERACIONAL                        —
PCPARCELDEPTO  MOTIVOINATIVACAO VARCHAR2(90)                              Motivo da Inativação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*