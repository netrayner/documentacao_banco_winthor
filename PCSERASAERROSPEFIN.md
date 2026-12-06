# 📊 Tabela: PCSERASAERROSPEFIN

### Estrutura de Colunas e Restrições

            Tabela        Coluna  Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSERASAERROSPEFIN        CODIGO   VARCHAR2(6)      Código de erros do serasa.    CHAVE PRIMÁRIA (PK)                        —
PCSERASAERROSPEFIN DESCRICAOERRO VARCHAR2(100)               Descrição do Erro            OPERACIONAL                        —
PCSERASAERROSPEFIN           PEF   VARCHAR2(1)                 Tipo Erro Pefin            OPERACIONAL                        —
PCSERASAERROSPEFIN        REMINF   VARCHAR2(1) Tipo Erro Remessa Informacional            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*