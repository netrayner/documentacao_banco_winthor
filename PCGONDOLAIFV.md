# 📊 Tabela: PCGONDOLAIFV

### Estrutura de Colunas e Restrições

      Tabela        Coluna   Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGONDOLAIFV   NUMCONTAGEM    NUMBER(8,0)                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCGONDOLAIFV       CODPROD    NUMBER(6,0)                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCGONDOLAIFV            QT   NUMBER(16,3)                           Sem descrição            OPERACIONAL                        —
PCGONDOLAIFV        PVENDA   NUMBER(12,3)                           Sem descrição            OPERACIONAL                        —
PCGONDOLAIFV       CODUSUR    NUMBER(4,0)                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCGONDOLAIFV        CGCCLI   VARCHAR2(18)                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCGONDOLAIFV OBSERVACAO_PC VARCHAR2(4000)                           Sem descrição            OPERACIONAL                        —
PCGONDOLAIFV    DTINCLUSAO           DATE  Data de Inclusão no registro            OPERACIONAL                        —
PCGONDOLAIFV   DTALTERACAO           DATE Data de Alteração no registro            OPERACIONAL                        —
PCGONDOLAIFV      QTPERDAS   NUMBER(16,3)          Quantidade de perdas            OPERACIONAL                        —
PCGONDOLAIFV   GIROSELLOUT   NUMBER(16,3)                  Giro Sellout            OPERACIONAL                        —
PCGONDOLAIFV     GIROMEDIO   NUMBER(16,3)                    Giro Medio            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*