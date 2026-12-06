# 📊 Tabela: PCDEVLOGCONSINCO

### Estrutura de Colunas e Restrições

          Tabela       Coluna   Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDEVLOGCONSINCO      DV_NAME  VARCHAR2(150)              Descrição do processo            OPERACIONAL                        —
PCDEVLOGCONSINCO   DV_MESSAGE  VARCHAR2(300)              Descrição do processo            OPERACIONAL                        —
PCDEVLOGCONSINCO DV_MESSAGE_2 VARCHAR2(4000) Descrição complementar do processo            OPERACIONAL                        —
PCDEVLOGCONSINCO      DV_DATE           DATE              Data do processamento            OPERACIONAL                        —
PCDEVLOGCONSINCO DV_TIMESTAMP   TIMESTAMP(6)       Data de execução do processo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*