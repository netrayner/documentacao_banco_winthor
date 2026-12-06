# 📊 Tabela: PCALIENACLIENTE

### Estrutura de Colunas e Restrições

         Tabela          Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCALIENACLIENTE          CODCLI  NUMBER(6,0)                                 Código do cliente    CHAVE PRIMÁRIA (PK)                        —
PCALIENACLIENTE       CODFILIAL  VARCHAR2(2)                                 Código da fililal            OPERACIONAL                        —
PCALIENACLIENTE         CODUSUR  NUMBER(4,0)                                Código do vendedor            OPERACIONAL                        —
PCALIENACLIENTE          CODCOB  VARCHAR2(4)                                Código da cobrança            OPERACIONAL                        —
PCALIENACLIENTE        CODPLPAG  NUMBER(4,0)                      Código do plano de pagamento            OPERACIONAL                        —
PCALIENACLIENTE          PRAZO1  NUMBER(4,0)                               Prazo da parcela 01            OPERACIONAL                        —
PCALIENACLIENTE          PRAZO2  NUMBER(4,0)                               Prazo da parcela 02            OPERACIONAL                        —
PCALIENACLIENTE          PRAZO3  NUMBER(4,0)                               Prazo da parcela 03            OPERACIONAL                        —
PCALIENACLIENTE          PRAZO4  NUMBER(4,0)                               Prazo da parcela 04            OPERACIONAL                        —
PCALIENACLIENTE          PRAZO5  NUMBER(4,0)                               Prazo da parcela 05            OPERACIONAL                        —
PCALIENACLIENTE          PRAZO6  NUMBER(4,0)                               Prazo da parcela 06            OPERACIONAL                        —
PCALIENACLIENTE          PRAZO7  NUMBER(4,0)                               Prazo da parcela 07            OPERACIONAL                        —
PCALIENACLIENTE          PRAZO8  NUMBER(4,0)                               Prazo da parcela 08            OPERACIONAL                        —
PCALIENACLIENTE          PRAZO9  NUMBER(4,0)                               Prazo da parcela 09            OPERACIONAL                        —
PCALIENACLIENTE         PRAZO10  NUMBER(4,0)                               Prazo da parcela 10            OPERACIONAL                        —
PCALIENACLIENTE         PRAZO11  NUMBER(4,0)                               Prazo da parcela 11            OPERACIONAL                        —
PCALIENACLIENTE         PRAZO12  NUMBER(4,0)                               Prazo da parcela 12            OPERACIONAL                        —
PCALIENACLIENTE       DTENTREGA  NUMBER(8,0)                    Período para Entrega (em dias)            OPERACIONAL                        —
PCALIENACLIENTE        DTFATURA  NUMBER(8,0)                Período para Faturamento (em dias)            OPERACIONAL                        —
PCALIENACLIENTE       CODTRANSP  NUMBER(6,0)                          Código da Transportadora            OPERACIONAL                        —
PCALIENACLIENTE           PRECO  VARCHAR2(2)                            Preço de Venda (A / T)            OPERACIONAL                        —
PCALIENACLIENTE IMPMENORUNIDADE  VARCHAR2(1) Importar pedido na menor unidade de venda (S / N)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*