# 📊 Tabela: PCGMPERIODO

### Estrutura de Colunas e Restrições

     Tabela        Coluna Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGMPERIODO        CODIGO NUMBER(10,0)                Código do período    CHAVE PRIMÁRIA (PK)                        —
PCGMPERIODO     DESCRICAO VARCHAR2(50)             Descrição do período            OPERACIONAL                        —
PCGMPERIODO PERIODICIDADE  VARCHAR2(1)         Periodo mensal ou diário            OPERACIONAL                        —
PCGMPERIODO   NUMEROMESES  NUMBER(2,0)              Quantidade de meses            OPERACIONAL                        —
PCGMPERIODO           MES  NUMBER(2,0) Número do mês inicial do período            OPERACIONAL                        —
PCGMPERIODO           ANO  NUMBER(4,0)                   Ano do período            OPERACIONAL                        —
PCGMPERIODO  DATAEXCLUSAO         DATE                 Data da exclusão            OPERACIONAL                        —
PCGMPERIODO        FILIAL  VARCHAR2(2)                Filial do período            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*