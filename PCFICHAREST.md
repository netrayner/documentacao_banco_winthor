# 📊 Tabela: PCFICHAREST

### Estrutura de Colunas e Restrições

     Tabela          Coluna Tipo/Tamanho                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFICHAREST       CODFILIAL  VARCHAR2(2)                                                 Código Filial            OPERACIONAL                        —
PCFICHAREST        NUMFICHA NUMBER(10,0)                                               Número da ficha            OPERACIONAL                        —
PCFICHAREST      DTINCLUSAO         DATE                                                 Data inclusão            OPERACIONAL                        —
PCFICHAREST      DTULTVENDA         DATE                              Data da última venda com a ficha            OPERACIONAL                        —
PCFICHAREST      CODFUNCINC  NUMBER(8,0)                     Código do funcionário que incluiu a ficha            OPERACIONAL                        —
PCFICHAREST CODFUNCULTVENDA  NUMBER(8,0) Código do funcionário que realizou a última venda com a ficha            OPERACIONAL                        —
PCFICHAREST        DTINATIV         DATE                                            Data da inativação            OPERACIONAL                        —
PCFICHAREST             OBS VARCHAR2(80)                                                    Observação            OPERACIONAL                        —
PCFICHAREST   CODFUNCINATIV  NUMBER(8,0)                   Código do funcionário que desativou a ficha            OPERACIONAL                        —
PCFICHAREST            TIPO  VARCHAR2(1)                                       Tipo Ficha ou Tipo Mesa            OPERACIONAL                        —
PCFICHAREST      CODINTERNO NUMBER(10,0)                     Código interno da ficha dentro da Catraca            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*