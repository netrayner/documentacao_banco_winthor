# 📊 Tabela: PCFLUPESQRAPIDA

### Estrutura de Colunas e Restrições

         Tabela              Coluna  Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFLUPESQRAPIDA         CODPESQUISA  VARCHAR2(25)              Código da pesquisa    CHAVE PRIMÁRIA (PK)                        —
PCFLUPESQRAPIDA          ID_EXTERNO  VARCHAR2(25)                  Id do Identity            OPERACIONAL                        —
PCFLUPESQRAPIDA NOME_EXIBICAO_PT_BR VARCHAR2(130) Nome para exibição em português            OPERACIONAL                        —
PCFLUPESQRAPIDA NOME_EXIBICAO_EN_US VARCHAR2(130)    Nome para exibição em inglês            OPERACIONAL                        —
PCFLUPESQRAPIDA          NOME_PT_BR VARCHAR2(130)               Nome em português            OPERACIONAL                        —
PCFLUPESQRAPIDA          NOME_EN_US VARCHAR2(130)                  Nome em inglês            OPERACIONAL                        —
PCFLUPESQRAPIDA     DESCRICAO_PT_BR VARCHAR2(255)          Descrição em português            OPERACIONAL                        —
PCFLUPESQRAPIDA     DESCRICAO_EN_US VARCHAR2(255)             Descrição em inglês            OPERACIONAL                        —
PCFLUPESQRAPIDA                 URL VARCHAR2(255)             URL base do serviço            OPERACIONAL                        —
PCFLUPESQRAPIDA            URLMODEL VARCHAR2(255)                   URL do modelo            OPERACIONAL                        —
PCFLUPESQRAPIDA             URLDATA VARCHAR2(255)                   URL dos dados            OPERACIONAL                        —
PCFLUPESQRAPIDA     URLAUTOCOMPLETE VARCHAR2(255)  URL para dados de autocomplete            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*