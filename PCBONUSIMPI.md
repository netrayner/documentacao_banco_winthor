# 📊 Tabela: PCBONUSIMPI

### Estrutura de Colunas e Restrições

     Tabela       Coluna Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBONUSIMPI     NUMBONUS  NUMBER(6,0)            Numero do Bonus    CHAVE PRIMÁRIA (PK)                        —
PCBONUSIMPI      CODPROD  NUMBER(6,0)          Codigo do produto    CHAVE PRIMÁRIA (PK)                        —
PCBONUSIMPI           QT NUMBER(20,6)       Quantidade dos itens            OPERACIONAL                        —
PCBONUSIMPI    CODFORNEC  NUMBER(6,0)       codigo do fornecedor            OPERACIONAL                        —
PCBONUSIMPI      CODEPTO  NUMBER(6,0)     codigo do departamento            OPERACIONAL                        —
PCBONUSIMPI      NUMLOTE VARCHAR2(15)             numero do lote            OPERACIONAL                        —
PCBONUSIMPI       NUMSEQ NUMBER(20,0)        numero de sequencia    CHAVE PRIMÁRIA (PK)                        —
PCBONUSIMPI   QTDIGITADA NUMBER(20,6)      data que foi digitado            OPERACIONAL                        —
PCBONUSIMPI   DTVALIDADE         DATE           data da validade            OPERACIONAL                        —
PCBONUSIMPI   QTAVARIADA NUMBER(20,6)        quantidade avariada            OPERACIONAL                        —
PCBONUSIMPI DTFABRICACAO         DATE         data de fabricacao            OPERACIONAL                        —
PCBONUSIMPI    CODMOTIVO  NUMBER(4,0)           codigo do motivo            OPERACIONAL                        —
PCBONUSIMPI       DTCONF         DATE Data da Digitação do Bonus            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*