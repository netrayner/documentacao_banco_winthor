# 📊 Tabela: PCPHILIPMORRIS

### Estrutura de Colunas e Restrições

        Tabela       Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPHILIPMORRIS       CODCLI  NUMBER(6,0)   Código do cliente    CHAVE PRIMÁRIA (PK)                        —
PCPHILIPMORRIS    AREAVENDA  VARCHAR2(3)       Área de venda            OPERACIONAL                        —
PCPHILIPMORRIS   SETORVENDA  VARCHAR2(3)      Setor de venda            OPERACIONAL                        —
PCPHILIPMORRIS    ZONAVENDA  VARCHAR2(5)       Zona de venda            OPERACIONAL                        —
PCPHILIPMORRIS    STATUSCLI  VARCHAR2(1)   Status do cliente            OPERACIONAL                        —
PCPHILIPMORRIS      DTALTER         DATE   Data da alteração            OPERACIONAL                        —
PCPHILIPMORRIS VISIBILIDADE  VARCHAR2(1)        Visibilidade            OPERACIONAL                        —
PCPHILIPMORRIS   KEYACCOUNT  VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCPHILIPMORRIS          PMB NUMBER(10,0)                 Sem descrição            OPERACIONAL                        —
PCPHILIPMORRIS          BAT NUMBER(10,0)                 Sem descrição            OPERACIONAL                        —
PCPHILIPMORRIS          CPW NUMBER(10,0)                 Sem descrição            OPERACIONAL                        —
PCPHILIPMORRIS      MERCHAN  NUMBER(3,0)                 Sem descrição            OPERACIONAL                        —
PCPHILIPMORRIS  TIPOMERCHAN  VARCHAR2(3)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*