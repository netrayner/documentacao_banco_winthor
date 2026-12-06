# 📊 Tabela: PCCOTACAOMOEDAI

### Estrutura de Colunas e Restrições

         Tabela         Coluna Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOTACAOMOEDAI         CODIGO  NUMBER(6,0)                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTACAOMOEDAI    DATACOTACAO         DATE                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTACAOMOEDAI        COTACAO NUMBER(18,6)                                       Sem descrição            OPERACIONAL                        —
PCCOTACAOMOEDAI  COTACAOCOMPRA NUMBER(12,6) Valor da Cotação Livre (Compra) da moeda.            OPERACIONAL                        —
PCCOTACAOMOEDAI   COTACAOVENDA NUMBER(12,6)  Valor da Cotação Livre (Venda) da moeda.            OPERACIONAL                        —
PCCOTACAOMOEDAI   TIPOPARIDADE  VARCHAR2(1)                          Tipo de paridade            OPERACIONAL                        —
PCCOTACAOMOEDAI PARIDADECOMPRA NUMBER(12,6)    Paridade em relação ao dolar de compra            OPERACIONAL                        —
PCCOTACAOMOEDAI  PARIDADEVENDA NUMBER(12,6)     Paridade em relação ao dolar de venda            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*