# 📊 Tabela: PCPRODSIMILAR

### Estrutura de Colunas e Restrições

       Tabela           Coluna Tipo/Tamanho                                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODSIMILAR        CODFILIAL  VARCHAR2(2)                                                 Código da filial .            OPERACIONAL                        —
PCPRODSIMILAR    CODPRODMASTER  NUMBER(6,0)                                          Código do Produto Master.            OPERACIONAL                        —
PCPRODSIMILAR CODPRODPRINCIPAL  NUMBER(6,0)                                       Código do Produto Principal.            OPERACIONAL                        —
PCPRODSIMILAR   CODPRODSIMILAR  NUMBER(6,0)                                         Código do Produto Similar.            OPERACIONAL                        —
PCPRODSIMILAR         NUMORDEM  NUMBER(3,0) Define a prioridade da produção no caso de troca de Matéria Prima.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*