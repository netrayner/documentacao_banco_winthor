# 📊 Tabela: PCCONSOLIDAMES

### Estrutura de Colunas e Restrições

        Tabela          Coluna Tipo/Tamanho                                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONSOLIDAMES            TIPO  VARCHAR2(1) Define o tipo de consolidação: PCAUXPROD = "P", PCAUXCLI = "C", PCAUXFOR = "F", VENDA = "V"     CHAVE PRIMÁRIA (PK)                        —
PCCONSOLIDAMES          CODIGO  NUMBER(9,0)                                                   Codigo definido pelo tipo de consolidação.    CHAVE PRIMÁRIA (PK)                        —
PCCONSOLIDAMES       CODFILIAL  VARCHAR2(2)                                                                Código da filial consolidado.    CHAVE PRIMÁRIA (PK)                        —
PCCONSOLIDAMES             MES  NUMBER(2,0)                                                                             Mês consolidado.    CHAVE PRIMÁRIA (PK)                        —
PCCONSOLIDAMES             ANO  NUMBER(4,0)                                                                             Ano consolidado.    CHAVE PRIMÁRIA (PK)                        —
PCCONSOLIDAMES         QTVENDA NUMBER(22,6)                                                     Quantidade venda consolidado no período.            OPERACIONAL                        —
PCCONSOLIDAMES         VLVENDA NUMBER(22,6)                                                       Valor da venda consolidado no período.            OPERACIONAL                        —
PCCONSOLIDAMES        VLCOMPRA NUMBER(22,6)                                                      Valor da compra consolidado no período.            OPERACIONAL                        —
PCCONSOLIDAMES     QTPRODUZIDA NUMBER(22,6)                                                                        Quantidade Produzida.            OPERACIONAL                        —
PCCONSOLIDAMES        QTCOMPRA NUMBER(22,6)                                                                    Quantidade compra por mês            OPERACIONAL                        —
PCCONSOLIDAMES QTDEVFORNECEDOR NUMBER(22,6)                                                 Quantidade de devolução a fornecedor por mês            OPERACIONAL                        —
PCCONSOLIDAMES    QTDEVCLIENTE NUMBER(22,6)                                                           Quantidade de devolução de cliente            OPERACIONAL                        —
PCCONSOLIDAMES     VLULTENTMES NUMBER(18,6)                                                             Média do valor da última entrada            OPERACIONAL                        —
PCCONSOLIDAMES   VLPONDSAIDMES NUMBER(18,6)                                                        Média ponderada das vendas no período            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*