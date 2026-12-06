# 📊 Tabela: PCREDECLIENTE

### Estrutura de Colunas e Restrições

       Tabela        Coluna Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREDECLIENTE       CODREDE  NUMBER(4,0)                         Indica o código da rede.    CHAVE PRIMÁRIA (PK)                        —
PCREDECLIENTE     DESCRICAO VARCHAR2(60)                      Indica a descrição da rede.            OPERACIONAL                        —
PCREDECLIENTE    DTCADASTRO         DATE               Indica a data de cadastro da rede.            OPERACIONAL                        —
PCREDECLIENTE    CODFUNCCAD  NUMBER(8,0)    Indica o funcionario que cadastrou o cliente.            OPERACIONAL                        —
PCREDECLIENTE      DTULTALT         DATE               Indica a data da última alteração.            OPERACIONAL                        —
PCREDECLIENTE CODFUNCULTALT  NUMBER(8,0) Indica o funcionario que fez a ultima alteração.            OPERACIONAL                        —
PCREDECLIENTE    DTMXSALTER         DATE                                              Sem descrição            OPERACIONAL                        —
PCREDECLIENTE DATAALTERACAO         DATE         Indica a data que a tabela foi alterada             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*