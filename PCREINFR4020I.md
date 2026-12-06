# 📊 Tabela: PCREINFR4020I

### Estrutura de Colunas e Restrições

       Tabela      Coluna  Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREINFR4020I          ID   NUMBER(8,0)                        Identificador    CHAVE PRIMÁRIA (PK)                        —
PCREINFR4020I   R4020C_ID   NUMBER(8,0)     Identificador do R4020 cabeçalho            OPERACIONAL                        —
PCREINFR4020I      RECNUM  NUMBER(22,0)              RecNum da tabela PCLANC            OPERACIONAL                        —
PCREINFR4020I      STATUS VARCHAR2(100)                   Status do registro            OPERACIONAL                        —
PCREINFR4020I RETIFICACAO   VARCHAR2(1) Controle de processo em retificação.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*