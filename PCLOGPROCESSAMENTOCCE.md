# 📊 Tabela: PCLOGPROCESSAMENTOCCE

### Estrutura de Colunas e Restrições

               Tabela         Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGPROCESSAMENTOCCE         CODCCE NUMBER(10,0)   Código da Carta de Correção    CHAVE PRIMÁRIA (PK)                        —
PCLOGPROCESSAMENTOCCE            LOG         CLOB              Descrição do Log            OPERACIONAL                        —
PCLOGPROCESSAMENTOCCE DTAHORAGERACAO         DATE Data e hora da geração do log            OPERACIONAL                        —
PCLOGPROCESSAMENTOCCE          ORDEM  NUMBER(6,0)        Ordem do Processamento    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*