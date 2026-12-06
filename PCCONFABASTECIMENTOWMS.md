# 📊 Tabela: PCCONFABASTECIMENTOWMS

### Estrutura de Colunas e Restrições

                Tabela                         Coluna  Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFABASTECIMENTOWMS                    CODOPERACAO   NUMBER(4,0)                                   Código da operação    CHAVE PRIMÁRIA (PK)                        —
PCCONFABASTECIMENTOWMS                      DESCRICAO VARCHAR2(100)             Descrição modelo abastecimento corretivo            OPERACIONAL                        —
PCCONFABASTECIMENTOWMS    TIPOPRIORIDADEABASTECIMENTO  VARCHAR2(15)         Define o tipo da prioridade do abastecimento            OPERACIONAL                        —
PCCONFABASTECIMENTOWMS   TIPOTRATAMENTOQTDEFRACIONADA  VARCHAR2(15) Define o tipo do tratamento da quantidade fracionada            OPERACIONAL                        —
PCCONFABASTECIMENTOWMS     TIPOABASTECIMENTOCORRETIVO  VARCHAR2(15)             Define o tipo do abastecimento corretivo            OPERACIONAL                        —
PCCONFABASTECIMENTOWMS ABASTECEPICKINGVENDAPELOMASTER   VARCHAR2(1)       Define se abastece o picking venda pelo master            OPERACIONAL                        —
PCCONFABASTECIMENTOWMS USAENDERECOPREPICKINGPARAVENDA   VARCHAR2(1)      Define se usa o endereço pré-picking para venda            OPERACIONAL                        —
PCCONFABASTECIMENTOWMS MOVIMENTACAOHORIZONTALVERTICAL   VARCHAR2(1)   Define se utiliza movimentação horizontal vertical            OPERACIONAL                        —
PCCONFABASTECIMENTOWMS                          ATIVO       CHAR(1)      Informa se o modelo de abastecimento está ativo            OPERACIONAL                        —
PCCONFABASTECIMENTOWMS              CODCONTROLEACESSO   NUMBER(3,0) Código controle de acesso ao modelo de abastecimento            OPERACIONAL                        —
PCCONFABASTECIMENTOWMS           USAENDERECOLOJAABAST       CHAR(1)           Considerar estoque loja para abastecimento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*