# 📊 Tabela: PCAPLICVERBAPEDI

### Estrutura de Colunas e Restrições

          Tabela           Coluna Tipo/Tamanho                                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAPLICVERBAPEDI         NUMVERBA  NUMBER(6,0)                                  Número da verba utilizado na aplicação.            OPERACIONAL                        —
PCAPLICVERBAPEDI             DATA         DATE                                                Data e hora da aplicação.            OPERACIONAL                        —
PCAPLICVERBAPEDI         NUMAPLIC NUMBER(18,6)                                                     Número da aplicação.    CHAVE PRIMÁRIA (PK)                        —
PCAPLICVERBAPEDI          CODPROD  NUMBER(6,0)                                Código do produto utilizado na aplicação.    CHAVE PRIMÁRIA (PK)                        —
PCAPLICVERBAPEDI        NUMSEQPED  NUMBER(6,0) Número de seqüência do item no pedido(caso seja o mesmo item no pedido).    CHAVE PRIMÁRIA (PK)                        —
PCAPLICVERBAPEDI       VLVERBACMV NUMBER(18,6)                               Valor utilizado na  aplicação rebaixa CMV.            OPERACIONAL                        —
PCAPLICVERBAPEDI           NUMPED NUMBER(10,0)                        Número do pedido de venda utilizado na aplicação.    CHAVE PRIMÁRIA (PK)                        —
PCAPLICVERBAPEDI        CODFILIAL  VARCHAR2(2)                                 Código da filial utilizado na aplicação.            OPERACIONAL                        —
PCAPLICVERBAPEDI       ROTINALANC  NUMBER(6,0)                                 Código da rotina utilizado na aplicação.            OPERACIONAL                        —
PCAPLICVERBAPEDI          CODFUNC  NUMBER(8,0)                              Código do usuário que executou a aplicação.            OPERACIONAL                        —
PCAPLICVERBAPEDI    VLCUSTOFINANT NUMBER(18,6)                                 Valor do custo financeiro anterior (CMV)            OPERACIONAL                        —
PCAPLICVERBAPEDI   VLCUSTOREALANT NUMBER(18,6)                                       Valor do custo real anterior (CMV)            OPERACIONAL                        —
PCAPLICVERBAPEDI     CODPRODPRINC  NUMBER(9,0)                                             Código do produto principal            OPERACIONAL                        —
PCAPLICVERBAPEDI ROTINALANCVERSAO VARCHAR2(32)                                                Gravar a rotina e versão            OPERACIONAL                        —
PCAPLICVERBAPEDI           QTITEM NUMBER(20,6)                                             Quantidade do item rebaixado            OPERACIONAL                        —
PCAPLICVERBAPEDI   QTTOTALREBAIXA NUMBER(20,6)                            Quantidade total da familia do item rebaixado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*