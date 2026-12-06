# 📊 Tabela: PCMOVENT_SII

### Estrutura de Colunas e Restrições

      Tabela      Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVENT_SII   CODFILIAL  VARCHAR2(2)   Código da filial.    CHAVE PRIMÁRIA (PK)                        —
PCMOVENT_SII NUMTRANSENT NUMBER(10,0)  Num.Trans.Entrada.    CHAVE PRIMÁRIA (PK)                        —
PCMOVENT_SII     CODPROD  NUMBER(6,0)     Código Produto.    CHAVE PRIMÁRIA (PK)                        —
PCMOVENT_SII        DATA         DATE               Data.            OPERACIONAL                        —
PCMOVENT_SII      QTCONT NUMBER(20,6)         Qt.Entrada.            OPERACIONAL                        —
PCMOVENT_SII       SALDO NUMBER(20,6)      Saldo Entrada.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*