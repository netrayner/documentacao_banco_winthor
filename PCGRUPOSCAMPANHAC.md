# 📊 Tabela: PCGRUPOSCAMPANHAC

### Estrutura de Colunas e Restrições

           Tabela        Coluna  Tipo/Tamanho                                                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGRUPOSCAMPANHAC      CODGRUPO   NUMBER(6,0)                                                                                              Código do grupo.    CHAVE PRIMÁRIA (PK)                        —
PCGRUPOSCAMPANHAC          TIPO   VARCHAR2(2)                                                                                                Tipo do grupo.            OPERACIONAL                        —
PCGRUPOSCAMPANHAC     CODFILIAL   VARCHAR2(2)                                                                                       Código filial do grupo.            OPERACIONAL                        —
PCGRUPOSCAMPANHAC     DESCRICAO VARCHAR2(100)                                                                                           Descrição do grupo.            OPERACIONAL                        —
PCGRUPOSCAMPANHAC    DTEXCLUSAO          DATE                                                                                       Data exclusão do grupo.            OPERACIONAL                        —
PCGRUPOSCAMPANHAC    DTINCLUSAO          DATE                                                                                       Data inclusão do grupo.            OPERACIONAL                        —
PCGRUPOSCAMPANHAC       CODFUNC   NUMBER(8,0)                                                                                           Código funcionário.            OPERACIONAL                        —
PCGRUPOSCAMPANHAC    DTMXSALTER          DATE                                                                                                           Sem descrição            OPERACIONAL                        —
PCGRUPOSCAMPANHAC DATAALTERACAO          DATE Data de alteração, caso algum registro seja inserido e/ ou alterado na tabela, independente do tipo do grupo.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*