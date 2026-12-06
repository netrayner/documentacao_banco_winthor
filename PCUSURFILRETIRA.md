# 📊 Tabela: PCUSURFILRETIRA

### Estrutura de Colunas e Restrições

         Tabela          Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCUSURFILRETIRA          CODIGO NUMBER(10,0)            identificador do registro    CHAVE PRIMÁRIA (PK)                        —
PCUSURFILRETIRA         CODUSUR  NUMBER(4,0)                        Código do RCA            OPERACIONAL                        —
PCUSURFILRETIRA         CODFUNC  NUMBER(6,0) Código do usuário no menu do winthor            OPERACIONAL                        —
PCUSURFILRETIRA       ORIGEMPED  VARCHAR2(2)                     Origem do pedido            OPERACIONAL                        —
PCUSURFILRETIRA CODFILIALRETIRA  VARCHAR2(2)              Código da filial retira            OPERACIONAL                        —
PCUSURFILRETIRA  CODFILIALVENDA  VARCHAR2(2)            Código da filial de venda            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*