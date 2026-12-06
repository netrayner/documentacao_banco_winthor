# 📊 Tabela: PCMENSAGEMNFE

### Estrutura de Colunas e Restrições

       Tabela        Coluna  Tipo/Tamanho                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMENSAGEMNFE   CODMENSAGEM   NUMBER(6,0)                                                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMENSAGEMNFE     DESCRICAO VARCHAR2(180)                                                          Sem descrição            OPERACIONAL                        —
PCMENSAGEMNFE       SOLUCAO          CLOB            Gravar o hint de ajuda para solução dos problemas            OPERACIONAL                        —
PCMENSAGEMNFE REJEICAOSEFAZ   VARCHAR2(1) Indica se a rejeição é proveniente da SEFAZ ou do DocFiscal.    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*