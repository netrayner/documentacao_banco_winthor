# 📊 Tabela: PCEVENTOSNFE

### Estrutura de Colunas e Restrições

      Tabela          Coluna Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEVENTOSNFE        CHAVENFE VARCHAR2(44)                       Chave da NFe    CHAVE PRIMÁRIA (PK)                        —
PCEVENTOSNFE    CODIGOEVENTO  VARCHAR2(6)     Código identificador do evento    CHAVE PRIMÁRIA (PK)                        —
PCEVENTOSNFE    NUMSEQEVENTO  VARCHAR2(3)         Número sequencia do evento    CHAVE PRIMÁRIA (PK)                        —
PCEVENTOSNFE PROTOCOLOEVENTO  VARCHAR2(3) Protocolo de autorização do evento            OPERACIONAL                        —
PCEVENTOSNFE      DATAEVENTO         DATE      Data de autorização do evento            OPERACIONAL                        —
PCEVENTOSNFE       XMLEVENTO         CLOB       XML de autorização do evento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*