# 📊 Tabela: PCOCORCHPROPRIO

### Estrutura de Colunas e Restrições

         Tabela         Coluna  Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCOCORCHPROPRIO  NUMOCORRENCIA  NUMBER(10,0)         Número da Ocorrência    CHAVE PRIMÁRIA (PK)                        —
PCOCORCHPROPRIO  CODOCORRENCIA   NUMBER(2,0)         Código da Ocorrência            OPERACIONAL                        —
PCOCORCHPROPRIO      DESCRICAO VARCHAR2(200)      Descrição da Ocorrência            OPERACIONAL                        —
PCOCORCHPROPRIO           DATA          DATE           Data da Ocorrência            OPERACIONAL                        —
PCOCORCHPROPRIO       NUMCAIXA   NUMBER(4,0)              Número do Caixa            OPERACIONAL                        —
PCOCORCHPROPRIO      CODFUNCCX   NUMBER(8,0)  Código do Operador de Caixa            OPERACIONAL                        —
PCOCORCHPROPRIO  NUMTRANSVENDA  NUMBER(10,0) Número da Transação de Venda            OPERACIONAL                        —
PCOCORCHPROPRIO CODFUNCAUTORIZ   NUMBER(8,0) Código do Fiscal Autorizador            OPERACIONAL                        —
PCOCORCHPROPRIO      DTAUTORIZ          DATE          Data da Autorização            OPERACIONAL                        —
PCOCORCHPROPRIO      NUMCHEQUE  NUMBER(10,0)             Número do Cheque            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*