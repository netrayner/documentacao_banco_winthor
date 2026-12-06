# 📊 Tabela: PCSEMANASMES

### Estrutura de Colunas e Restrições

      Tabela     Coluna Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSEMANASMES  NUMSEMANA  NUMBER(1,0)      Indica o número da semana.    CHAVE PRIMÁRIA (PK)                        —
PCSEMANASMES        MES  NUMBER(2,0)                   Indica o mês.    CHAVE PRIMÁRIA (PK)                        —
PCSEMANASMES        ANO  NUMBER(4,0)                   Indica o ano.    CHAVE PRIMÁRIA (PK)                        —
PCSEMANASMES DIAINICIAL  NUMBER(2,0) Indica o dia inicial da semana.            OPERACIONAL                        —
PCSEMANASMES   DIAFINAL  NUMBER(2,0)   Indica o dia final da semana.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*