# 📊 Tabela: PCCEST

### Estrutura de Colunas e Restrições

Tabela         Coluna  Tipo/Tamanho                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCEST         CODIGO   NUMBER(6,0)                                                   Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCEST  DESCRICAOCEST VARCHAR2(450)                                                   Sem descrição            OPERACIONAL                        —
PCCEST        CODCEST   VARCHAR2(7)                                                   Sem descrição            OPERACIONAL                        —
PCCEST            NCM  VARCHAR2(15)                                        NCM do produto            OPERACIONAL                        —
PCCEST CODCONTROLE560   NUMBER(4,0) Código de controle referente a inserts da rotian 560.            OPERACIONAL                        —
PCCEST     DTULTALTER          DATE                              Data de ultima alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*