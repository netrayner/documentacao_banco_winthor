# 📊 Tabela: PCFATOGERADOR

### Estrutura de Colunas e Restrições

       Tabela         Coluna Tipo/Tamanho                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFATOGERADOR CODFATOGERADOR  NUMBER(8,0)                              Indica o código do fato gerador    CHAVE PRIMÁRIA (PK)                        —
PCFATOGERADOR      DESCRICAO VARCHAR2(60)                           Indica o descrição do fato gerador            OPERACIONAL                        —
PCFATOGERADOR SQLFATOGERADOR         CLOB Indica o SQL do fato gerador responsável pela regra contábil            OPERACIONAL                        —
PCFATOGERADOR TIPOLANCAMENTO  VARCHAR2(2)                Indica o tipo do fato gerador da movimentação            OPERACIONAL                        —
PCFATOGERADOR     OBSERVACAO         CLOB                         Indica a observação do fato gerador.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*