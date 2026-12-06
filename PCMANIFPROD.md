# 📊 Tabela: PCMANIFPROD

### Estrutura de Colunas e Restrições

     Tabela           Coluna Tipo/Tamanho                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMANIFPROD         NUMMANIF  NUMBER(8,0)               Código de produto incluido em uma Manifestação.            OPERACIONAL                        —
PCMANIFPROD           NUMSEQ  NUMBER(2,0) Número da Manifestação à qual a seleção de produtos pertence.            OPERACIONAL                        —
PCMANIFPROD          CODPROD  NUMBER(6,0)                          Número de sequencia da Manifestação.            OPERACIONAL                        —
PCMANIFPROD      QTRECLAMADA NUMBER(20,6)  Indica a quantidade reclamada/avaria informada pelo cliente.            OPERACIONAL                        —
PCMANIFPROD          NUMNOTA NUMBER(10,0)                                                Numero da Nota            OPERACIONAL                        —
PCMANIFPROD     CODMOTORISTA  NUMBER(8,0)                                           Código do Motorista            OPERACIONAL                        —
PCMANIFPROD           CODRCA  NUMBER(4,0)                                                 Código do Rca            OPERACIONAL                        —
PCMANIFPROD CODTRANSPORTADOR  NUMBER(6,0)                                       Código do Transportador            OPERACIONAL                        —
PCMANIFPROD      CODAJUDANTE  NUMBER(8,0)                             Identifica o ajudate do motorista            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*