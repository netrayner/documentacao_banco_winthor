# 📊 Tabela: PCGONDOLAFV

### Estrutura de Colunas e Restrições

     Tabela        Coluna   Tipo/Tamanho                                                                                                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGONDOLAFV     IMPORTADO    NUMBER(1,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCGONDOLAFV   NUMCONTAGEM    NUMBER(8,0)                                                                                                                                                   Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCGONDOLAFV    DTCONTAGEM           DATE                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCGONDOLAFV       CODUSUR    NUMBER(4,0)                                                                                                                                                   Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCGONDOLAFV        CGCCLI   VARCHAR2(18)                                                                                                                                                   Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCGONDOLAFV       CODCONC    VARCHAR2(4)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCGONDOLAFV   HORAINICIAL    NUMBER(2,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCGONDOLAFV     HORAFINAL    NUMBER(2,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCGONDOLAFV OBSERVACAO_PC VARCHAR2(4000)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCGONDOLAFV    DTINCLUSAO           DATE                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCGONDOLAFV        CODCLI    NUMBER(6,0) Codigo do cliente que será usado em conjunto com o campo cnpj para identificar o cliente no caso de ter no cadastro mais de um cliente com mesmo cnpj            OPERACIONAL                        —
PCGONDOLAFV   DTALTERACAO           DATE                                                                                                                         Data de Alteração no registro            OPERACIONAL                        —
PCGONDOLAFV     NUMVISITA   NUMBER(10,0)                                                                                                                                      Numero da visita            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*