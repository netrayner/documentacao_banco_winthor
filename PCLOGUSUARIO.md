# 📊 Tabela: PCLOGUSUARIO

### Estrutura de Colunas e Restrições

      Tabela               Coluna  Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGUSUARIO            CODIGOLOG        NUMBER                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLOGUSUARIO          NOMEUSUARIO  VARCHAR2(40)                                 Sem descrição            OPERACIONAL                        —
PCLOGUSUARIO        DATAHORALOGON          DATE                                 Sem descrição            OPERACIONAL                        —
PCLOGUSUARIO       DATAHORALOGOFF          DATE                                 Sem descrição            OPERACIONAL                        —
PCLOGUSUARIO          NOMEMAQUINA VARCHAR2(255)                                 Sem descrição            OPERACIONAL                        —
PCLOGUSUARIO         SUCESSOLOGON       CHAR(1)                                 Sem descrição            OPERACIONAL                        —
PCLOGUSUARIO MOTIVOINSUCESSOLOGON VARCHAR2(255)                                 Sem descrição            OPERACIONAL                        —
PCLOGUSUARIO             IPORIGEM  VARCHAR2(60) IP de origem da requisição de logon            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*