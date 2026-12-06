# 📊 Tabela: PCFECHACXCEGO

### Estrutura de Colunas e Restrições

       Tabela             Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFECHACXCEGO             CODCOB  VARCHAR2(4)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCFECHACXCEGO           NUMCAIXA  NUMBER(4,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCFECHACXCEGO          CODFUNCCX  NUMBER(8,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCFECHACXCEGO               DATA         DATE                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCFECHACXCEGO              VALOR NUMBER(16,3)                                  Sem descrição            OPERACIONAL                        —
PCFECHACXCEGO          EXPORTADO  VARCHAR2(1)        Flag se a exportação ocorreu.            OPERACIONAL                        —
PCFECHACXCEGO       DTEXPORTACAO         DATE  Data de Exportação para o Servidor.            OPERACIONAL                        —
PCFECHACXCEGO NUMFECHAMENTOMOVCX NUMBER(10,0) Numero do fechamento da movimentacao            OPERACIONAL                        —
PCFECHACXCEGO      DTMOVIMENTOCX         DATE       Data da movimentacao do caixa.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*