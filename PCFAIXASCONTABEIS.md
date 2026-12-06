# 📊 Tabela: PCFAIXASCONTABEIS

### Estrutura de Colunas e Restrições

           Tabela           Coluna Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFAIXASCONTABEIS CODFAIXACONTABIL NUMBER(10,0)                            Código da faixa contabil    CHAVE PRIMÁRIA (PK)                        —
PCFAIXASCONTABEIS        DESCRICAO VARCHAR2(80)                         Descrição da faixa contabil            OPERACIONAL                        —
PCFAIXASCONTABEIS       VALORMENOR NUMBER(18,2)                  Valor que indica prejuizo da faixa            OPERACIONAL                        —
PCFAIXASCONTABEIS    VALORINTERINI NUMBER(18,2) Valor que indica o valor inicial da faixa aceitavel            OPERACIONAL                        —
PCFAIXASCONTABEIS    VALORINTERFIM NUMBER(18,2)   Valor que indica o valor final da faixa aceitavel            OPERACIONAL                        —
PCFAIXASCONTABEIS       VALORMAIOR NUMBER(18,2)   Valor que indica o começo do valor ideal da faixa            OPERACIONAL                        —
PCFAIXASCONTABEIS           STATUS  VARCHAR2(2)     Status que indica se a faixa está ativa ou não.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*