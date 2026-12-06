# 📊 Tabela: PCORCAVENDAIPECA

### Estrutura de Colunas e Restrições

          Tabela         Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCORCAVENDAIPECA        NUMORCA NUMBER(10,0)                      Número do Orçameno            OPERACIONAL                        —
PCORCAVENDAIPECA        CODPECA NUMBER(15,0)                          Código da Peça            OPERACIONAL                        —
PCORCAVENDAIPECA PRECOORCAMENTO NUMBER(24,6)              Preço da peça no Orçamento            OPERACIONAL                        —
PCORCAVENDAIPECA          QTPED NUMBER(20,6)                            Qtde. Pedida            OPERACIONAL                        —
PCORCAVENDAIPECA     DTEXCLUSAO         DATE                        Data de Exclusão            OPERACIONAL                        —
PCORCAVENDAIPECA         NUMSEQ  NUMBER(6,0) Número de Sequência de Inclusão da Peça            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*