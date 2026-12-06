# 📊 Tabela: PCGMMETAAPROV

### Estrutura de Colunas e Restrições

       Tabela     Coluna  Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGMMETAAPROV     CODIGO  NUMBER(10,0)                Código do log    CHAVE PRIMÁRIA (PK)                        —
PCGMMETAAPROV       DATA          DATE             Data da inclusão            OPERACIONAL                        —
PCGMMETAAPROV CODUSUARIO   NUMBER(8,0) Código do usuário do sistema            OPERACIONAL                        —
PCGMMETAAPROV   SITUACAO   VARCHAR2(2)             Situação da meta            OPERACIONAL                        —
PCGMMETAAPROV OBSERVACAO VARCHAR2(100)       Observação sobre o log            OPERACIONAL                        —
PCGMMETAAPROV    CODMETA  NUMBER(10,0)               Código da meta            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*