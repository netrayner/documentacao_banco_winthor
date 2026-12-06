# 📊 Tabela: PCVISITAFV

### Estrutura de Colunas e Restrições

    Tabela        Coluna   Tipo/Tamanho                                                                                                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVISITAFV     CODMOTIVO    NUMBER(6,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCVISITAFV          DATA           DATE                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCVISITAFV   HORAINICIAL    NUMBER(2,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCVISITAFV MINUTOINICIAL    NUMBER(2,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCVISITAFV     HORAFINAL    NUMBER(2,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCVISITAFV   MINUTOFINAL    NUMBER(2,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCVISITAFV       ASSUNTO VARCHAR2(4000)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCVISITAFV        CGCCLI   VARCHAR2(18)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCVISITAFV       CODUSUR    NUMBER(4,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCVISITAFV OBSERVACAO_PC VARCHAR2(4000)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCVISITAFV     IMPORTADO    NUMBER(1,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCVISITAFV    DTINCLUSAO           DATE                                                                                                               Grava Data e Hora da Última Importação.            OPERACIONAL                        —
PCVISITAFV        CODCLI    NUMBER(6,0) Codigo do cliente que será usado em conjunto com o campo cnpj para identificar o cliente no caso de ter no cadastro mais de um cliente com mesmo cnpj            OPERACIONAL                        —
PCVISITAFV   DTALTERACAO           DATE                                                                                                                         Data de Alteração no registro            OPERACIONAL                        —
PCVISITAFV       CODROTA    NUMBER(3,0)                                                                                                                                        Codigo da Rota            OPERACIONAL                        —
PCVISITAFV     LONGITUDE   VARCHAR2(20)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCVISITAFV      LATITUDE   VARCHAR2(20)                                                                                                                                                   Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*