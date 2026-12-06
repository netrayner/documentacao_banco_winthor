# 📊 Tabela: PCCAMPANHAI

### Estrutura de Colunas e Restrições

     Tabela      Coluna Tipo/Tamanho                                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCAMPANHAI CODCAMPANHA NUMBER(10,0)                                                           Indica o código da campanha de venda.    CHAVE PRIMÁRIA (PK)                        —
PCCAMPANHAI     CODPROD  NUMBER(6,0)                                    Indica o código do produto pertencente à campanha de vendas.    CHAVE PRIMÁRIA (PK)                        —
PCCAMPANHAI   CODFORNEC  NUMBER(6,0)                                                       Indica o código do fornecedor do produto.            OPERACIONAL                        —
PCCAMPANHAI OBRIGATORIO  VARCHAR2(1) Indica se este produto será ou não obrigatório a venda para considerar como cliente positivado.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*