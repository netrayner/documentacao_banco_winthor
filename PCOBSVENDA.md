# 📊 Tabela: PCOBSVENDA

### Estrutura de Colunas e Restrições

    Tabela    Coluna Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCOBSVENDA    CODOBS  NUMBER(6,0)    Codigo de identificacao da tabela     CHAVE PRIMÁRIA (PK)                        —
PCOBSVENDA DESCRICAO VARCHAR2(60) Descricao de cadastro das observacoes            OPERACIONAL                        —
PCOBSVENDA    TEXTO1 VARCHAR2(25)          Primeira observacao da venda            OPERACIONAL                        —
PCOBSVENDA    TEXTO2 VARCHAR2(50)           Segunda observacao da venda            OPERACIONAL                        —
PCOBSVENDA    TEXTO3 VARCHAR2(50)          Terceira observacao da venda            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*