# 📊 Tabela: PCAGENDAPEDCOMPRAC

### Estrutura de Colunas e Restrições

            Tabela        Coluna Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAGENDAPEDCOMPRAC     CODFILIAL  VARCHAR2(2)                    Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAPEDCOMPRAC            ID NUMBER(10,0) Número Identificação do Agendamento            OPERACIONAL                        —
PCAGENDAPEDCOMPRAC          DATA         DATE                 Data do agendamento    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAPEDCOMPRAC       HORAINI  VARCHAR2(5)          Hora inicio do agendamento    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAPEDCOMPRAC       HORAFIM  VARCHAR2(5)             Hora fim do agendamento    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAPEDCOMPRAC    CODUSURCAD  NUMBER(8,0)          Código do usuário cadastro            OPERACIONAL                        —
PCAGENDAPEDCOMPRAC       DATACAD         DATE                    Data do cadastro            OPERACIONAL                        —
PCAGENDAPEDCOMPRAC CODUSURULTALT  NUMBER(8,0)         Código do usuário alteração            OPERACIONAL                        —
PCAGENDAPEDCOMPRAC    DATAULTALT         DATE                   Data da alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*