# 📊 Tabela: PCCLIENTFILIALMED

### Estrutura de Colunas e Restrições

           Tabela           Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCLIENTFILIALMED           CODCLI  NUMBER(6,0)             Código do Cliente    CHAVE PRIMÁRIA (PK)                        —
PCCLIENTFILIALMED        CODFILIAL  VARCHAR2(2)              Código da Filial    CHAVE PRIMÁRIA (PK)                        —
PCCLIENTFILIALMED   CLIENTEFONTEST  VARCHAR2(1)              Calcula ST Fonte            OPERACIONAL                        —
PCCLIENTFILIALMED          REPASSE  VARCHAR2(1)               Calcula Repasse            OPERACIONAL                        —
PCCLIENTFILIALMED           CODCOB  VARCHAR2(4)            Código da Cobrança            OPERACIONAL                        —
PCCLIENTFILIALMED         CODPLPAG  NUMBER(4,0)     Código do Plano Pagamento            OPERACIONAL                        —
PCCLIENTFILIALMED    CODPLPAGETICO  NUMBER(4,0)    Código do Plano Pag. Ético            OPERACIONAL                        —
PCCLIENTFILIALMED CODPLPAGGENERICO  NUMBER(4,0) Código do Plano Pag. Genérico            OPERACIONAL                        —
PCCLIENTFILIALMED         CODUSUR1  NUMBER(4,0)                         RCA 1            OPERACIONAL                        —
PCCLIENTFILIALMED  CODFILIALRETIRA  VARCHAR2(2)       Código da Filial Retira            OPERACIONAL                        —
PCCLIENTFILIALMED          CODUSUR  NUMBER(4,0) Código do RCA padrão da venda            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*