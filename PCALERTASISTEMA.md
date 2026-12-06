# 📊 Tabela: PCALERTASISTEMA

### Estrutura de Colunas e Restrições

         Tabela     Coluna  Tipo/Tamanho     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCALERTASISTEMA         ID  NUMBER(10,0) Identificador do alerta    CHAVE PRIMÁRIA (PK)                        —
PCALERTASISTEMA   MENSAGEM VARCHAR2(250)      Mensagem do alerta            OPERACIONAL                        —
PCALERTASISTEMA     SCRIPT          CLOB        Script do alerta            OPERACIONAL                        —
PCALERTASISTEMA       TIPO VARCHAR2(250)          Tipo do alerta            OPERACIONAL                        —
PCALERTASISTEMA TIPOSCRIPT VARCHAR2(250)          Tipo do Script            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*