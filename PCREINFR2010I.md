# 📊 Tabela: PCREINFR2010I

### Estrutura de Colunas e Restrições

       Tabela      Coluna  Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREINFR2010I          ID   NUMBER(8,0)                       Identificador    CHAVE PRIMÁRIA (PK)                        —
PCREINFR2010I   R2010C_ID   NUMBER(8,0)    Identificador do R2010 cabecalho            OPERACIONAL                        —
PCREINFR2010I      RECNUM  NUMBER(22,0)             RecNum da tabela PCLANC            OPERACIONAL                        —
PCREINFR2010I      STATUS VARCHAR2(100)                  Status do registro            OPERACIONAL                        —
PCREINFR2010I RETIFICACAO   VARCHAR2(1) Controle de processo em retificação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*