# 📊 Tabela: PCSALDORCAFORNEC

### Estrutura de Colunas e Restrições

          Tabela           Coluna  Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSALDORCAFORNEC           CODIGO   NUMBER(6,0)       Código saldo rca/fornecedor.    CHAVE PRIMÁRIA (PK)                        —
PCSALDORCAFORNEC          CODUSUR   NUMBER(4,0)                 Código do usuário.            OPERACIONAL                        —
PCSALDORCAFORNEC        CODFORNEC   NUMBER(6,0)              Código do fornecedor.            OPERACIONAL                        —
PCSALDORCAFORNEC            DTALT          DATE                 Data de alteração.            OPERACIONAL                        —
PCSALDORCAFORNEC        VLLIMCRED  NUMBER(10,2)        Valor do limite de crédito.            OPERACIONAL                        —
PCSALDORCAFORNEC DTINICIOVIGENCIA          DATE       Data de início da vingência.            OPERACIONAL                        —
PCSALDORCAFORNEC    DTFIMVIGENCIA          DATE           Data de fim da vigência.            OPERACIONAL                        —
PCSALDORCAFORNEC       CODFUNCCAD   NUMBER(8,0) Código do funcionário de cadastro.            OPERACIONAL                        —
PCSALDORCAFORNEC           MOTIVO VARCHAR2(100)                Motivo de cadastro.            OPERACIONAL                        —
PCSALDORCAFORNEC        DTCRIACAO          DATE                   Data da criação.            OPERACIONAL                        —
PCSALDORCAFORNEC  MOTIVOALTERACAO VARCHAR2(100)               Motivo da alteração.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*