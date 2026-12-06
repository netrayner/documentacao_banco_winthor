# 📊 Tabela: PCPREENTDATAVALIDADE

### Estrutura de Colunas e Restrições

              Tabela     Coluna Tipo/Tamanho                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPREENTDATAVALIDADE   NUMBONUS  NUMBER(6,0)                 Informação referente ao número do bônus.    CHAVE PRIMÁRIA (PK)                        —
PCPREENTDATAVALIDADE    CODPROD  NUMBER(6,0)               Informação referente ao código do produto.    CHAVE PRIMÁRIA (PK)                        —
PCPREENTDATAVALIDADE    NUMLOTE VARCHAR2(15)                  Informação referente ao número do lote.    CHAVE PRIMÁRIA (PK)                        —
PCPREENTDATAVALIDADE         QT NUMBER(20,6)          Quantidade de entrada produto incluso no bônus.            OPERACIONAL                        —
PCPREENTDATAVALIDADE DTVALIDADE         DATE            Data de validade do produto contido no bônus.    CHAVE PRIMÁRIA (PK)                        —
PCPREENTDATAVALIDADE   QTAVARIA NUMBER(20,6) Quantidade de entrada avariada produto incluso no bônus.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*