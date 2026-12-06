# 📊 Tabela: PCBRINDEXPREMIOGENERICO

### Estrutura de Colunas e Restrições

                 Tabela         Coluna Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBRINDEXPREMIOGENERICO        CODBREX  NUMBER(6,0)     Código da campanha de brinde            OPERACIONAL                        —
PCBRINDEXPREMIOGENERICO           TIPO  VARCHAR2(2) Tipo de regra de prêmio genérico            OPERACIONAL                        —
PCBRINDEXPREMIOGENERICO         CODIGO  NUMBER(6,0)        Código do prêmio genérico            OPERACIONAL                        —
PCBRINDEXPREMIOGENERICO ACEITAMULTIPLO  VARCHAR2(1)           Aceita multplos rindes            OPERACIONAL                        —
PCBRINDEXPREMIOGENERICO          VALOR NUMBER(18,6)                  valor do prêmio            OPERACIONAL                        —
PCBRINDEXPREMIOGENERICO     GRUPOREGRA  NUMBER(6,0)      grupo da regra da camapanha            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*