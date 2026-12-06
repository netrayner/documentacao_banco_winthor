# 📊 Tabela: PCRASTREABILIDADE

### Estrutura de Colunas e Restrições

           Tabela          Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRASTREABILIDADE          NUMSEQ NUMBER(10,0)           NÚMERO DE SEQUENCIA    CHAVE PRIMÁRIA (PK)                        —
PCRASTREABILIDADE CODFILIALRETIRA  VARCHAR2(2)          CÓDIGO FILIAL RETIRA CHAVE ESTRANGEIRA (FK)                   PCFILIAL
PCRASTREABILIDADE         CODPROD  NUMBER(6,0)                CÓDIGO PRODUTO    CHAVE PRIMÁRIA (PK)                   PCPRODUT
PCRASTREABILIDADE           QTPED NUMBER(20,6)             QUANTIDADE PEDIDA            OPERACIONAL                        —
PCRASTREABILIDADE         QTATEND NUMBER(20,6)           QUANTIDADE ATENDIDA            OPERACIONAL                        —
PCRASTREABILIDADE          STATUS  VARCHAR2(1)     STATUS DA RASTREABILIDADE            OPERACIONAL                        —
PCRASTREABILIDADE             OBS         CLOB OBSERVAÇÃO DA RASTREABILIDADE            OPERACIONAL                        —
PCRASTREABILIDADE          NUMPED NUMBER(10,0)                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*