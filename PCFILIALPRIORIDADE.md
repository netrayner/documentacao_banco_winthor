# 📊 Tabela: PCFILIALPRIORIDADE

### Estrutura de Colunas e Restrições

            Tabela           Coluna Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILIALPRIORIDADE        CODFILIAL  VARCHAR2(2)                     Código da Filial Origem            OPERACIONAL                        —
PCFILIALPRIORIDADE CODFILIALDESTINO  VARCHAR2(2)                    Código da Filial Destino            OPERACIONAL                        —
PCFILIALPRIORIDADE       PRIORIDADE  NUMBER(2,0) Prioridade de Atendimento da Filial Destino            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*