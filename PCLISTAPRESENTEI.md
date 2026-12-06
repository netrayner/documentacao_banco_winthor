# 📊 Tabela: PCLISTAPRESENTEI

### Estrutura de Colunas e Restrições

          Tabela          Coluna   Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLISTAPRESENTEI        NUMLISTA    NUMBER(6,0)                    Número de Identificação da Lista    CHAVE PRIMÁRIA (PK)                        —
PCLISTAPRESENTEI          NUMSEQ    NUMBER(5,0)                           Número Sequencial do item            OPERACIONAL                        —
PCLISTAPRESENTEI     CODAUXILIAR   NUMBER(16,0)                                     Codigo Auxiliar    CHAVE PRIMÁRIA (PK)                        —
PCLISTAPRESENTEI         QTITENS   NUMBER(10,2)                                 Quantidade de Itens            OPERACIONAL                        —
PCLISTAPRESENTEI             OBS VARCHAR2(4000)                                  Observação do Item            OPERACIONAL                        —
PCLISTAPRESENTEI QTITENSVENDIDOS   NUMBER(10,2)                        Quantidade de Itens Vendidos            OPERACIONAL                        —
PCLISTAPRESENTEI    QTITENSDEVOL   NUMBER(10,2) QUANTIDADE DE ITENS DEVOLVIDOS DA LISTA DE PRESENTE            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*