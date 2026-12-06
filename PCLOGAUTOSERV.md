# 📊 Tabela: PCLOGAUTOSERV

### Estrutura de Colunas e Restrições

       Tabela        Coluna  Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGAUTOSERV     CODFILIAL   VARCHAR2(2)           Código da Filial            OPERACIONAL                        —
PCLOGAUTOSERV       CODFUNC   NUMBER(8,0)      Código do Funcionário            OPERACIONAL                        —
PCLOGAUTOSERV       DATALOG          DATE     Data de criação do Log            OPERACIONAL                        —
PCLOGAUTOSERV        COLUNA VARCHAR2(100)            Coluna Alterada            OPERACIONAL                        —
PCLOGAUTOSERV VALORALTERADO VARCHAR2(100)   Valor da Coluna alterado            OPERACIONAL                        —
PCLOGAUTOSERV VALORANTERIOR VARCHAR2(100) Valor anterior da Coluna              OPERACIONAL                        —
PCLOGAUTOSERV         CHAVE  VARCHAR2(25)         Chave do registro             OPERACIONAL                        —
PCLOGAUTOSERV     CODROTINA  VARCHAR2(40)             Nome da Rotina            OPERACIONAL                        —
PCLOGAUTOSERV        VERSAO  VARCHAR2(12)           Versão da Rotina            OPERACIONAL                        —
PCLOGAUTOSERV    NOMETABELA  VARCHAR2(40)             Nome da tabela            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*