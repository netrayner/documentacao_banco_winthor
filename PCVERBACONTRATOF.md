# 📊 Tabela: PCVERBACONTRATOF

### Estrutura de Colunas e Restrições

          Tabela        Coluna Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVERBACONTRATOF   NUMCONTRATO NUMBER(12,0)                       Número do contrato.    CHAVE PRIMÁRIA (PK)           PCVERBACONTRATOC
PCVERBACONTRATOF     CODFILIAL  VARCHAR2(2)                         Código da filial.    CHAVE PRIMÁRIA (PK)                        —
PCVERBACONTRATOF    DTINCLUSAO         DATE  Data de inclusão do contrato no sistema.            OPERACIONAL                        —
PCVERBACONTRATOF    DTEXCLUSAO         DATE                Data exclusão do contrato.            OPERACIONAL                        —
PCVERBACONTRATOF CODUSUARIOINC  NUMBER(6,0) Código do usuário que incluiu o contrato.            OPERACIONAL                        —
PCVERBACONTRATOF CODUSUARIOEXC  NUMBER(6,0) Código do usuário que excluiu o contrato.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*