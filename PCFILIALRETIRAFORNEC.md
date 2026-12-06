# 📊 Tabela: PCFILIALRETIRAFORNEC

### Estrutura de Colunas e Restrições

              Tabela          Coluna Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILIALRETIRAFORNEC       CODFILIAL  VARCHAR2(2)    Codigo da filial de faturamento    CHAVE PRIMÁRIA (PK)                        —
PCFILIALRETIRAFORNEC       CODFORNEC  NUMBER(6,0)               Código do fornecedor    CHAVE PRIMÁRIA (PK)                        —
PCFILIALRETIRAFORNEC       UFCLIENTE  VARCHAR2(2) Unidade federativa (UF) do cliente    CHAVE PRIMÁRIA (PK)                        —
PCFILIALRETIRAFORNEC CODFILIALRETIRA  VARCHAR2(2)            Código da filial retira            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*