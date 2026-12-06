# 📊 Tabela: PCFORMULACONTABIL

### Estrutura de Colunas e Restrições

           Tabela           Coluna   Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORMULACONTABIL    CODIGOFORMULA   NUMBER(10,0)      Código do índice contabil    CHAVE PRIMÁRIA (PK)                        —
PCFORMULACONTABIL        DESCRICAO   VARCHAR2(60)   Descrição do índice contabil            OPERACIONAL                        —
PCFORMULACONTABIL    CODPLANOCONTA    NUMBER(5,0)      Códido do plano de contas            OPERACIONAL                        —
PCFORMULACONTABIL          FORMULA VARCHAR2(2000) Formula definida para o índice            OPERACIONAL                        —
PCFORMULACONTABIL    CODTIPOINDICE   NUMBER(10,0)                            Sem descrição CHAVE ESTRANGEIRA (FK)       PCTIPOINDICECONTABIL
PCFORMULACONTABIL CODFAIXACONTABIL   NUMBER(10,0)       Código da faixa contabil            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*