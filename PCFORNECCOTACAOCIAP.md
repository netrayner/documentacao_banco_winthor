# 📊 Tabela: PCFORNECCOTACAOCIAP

### Estrutura de Colunas e Restrições

             Tabela     Coluna Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORNECCOTACAOCIAP  CODFORNEC  NUMBER(6,0)               Código do Fornecedor    CHAVE PRIMÁRIA (PK)                        —
PCFORNECCOTACAOCIAP NUMCOTACAO  NUMBER(8,0)                  Número da Cotação    CHAVE PRIMÁRIA (PK)                        —
PCFORNECCOTACAOCIAP   SITUACAO  VARCHAR2(1)                Situação da Cotação            OPERACIONAL                        —
PCFORNECCOTACAOCIAP CODPARCELA  NUMBER(6,0) Código da Parcela C.Pagar Previsto            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*