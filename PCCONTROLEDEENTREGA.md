# 📊 Tabela: PCCONTROLEDEENTREGA

### Estrutura de Colunas e Restrições

             Tabela              Coluna  Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTROLEDEENTREGA       NUMTRANSVENDA  NUMBER(10,0)                 Indica o numero de transação de venda.    CHAVE PRIMÁRIA (PK)                        —
PCCONTROLEDEENTREGA     CODPRACADESTINO   NUMBER(6,0)                    Indica o código destino da entrega.            OPERACIONAL                        —
PCCONTROLEDEENTREGA            DATAHORA          DATE                       Indica o data e hora de geração.            OPERACIONAL                        —
PCCONTROLEDEENTREGA              CODCLI   NUMBER(6,0)                            Indica o código do cliente.            OPERACIONAL                        —
PCCONTROLEDEENTREGA           CODFILIAL   VARCHAR2(2)                             Indica o código da filial.            OPERACIONAL                        —
PCCONTROLEDEENTREGA        CODMOTORISTA   NUMBER(8,0)                          Indica o código do motorista.            OPERACIONAL                        —
PCCONTROLEDEENTREGA           DATASAIDA          DATE                         Indica o data e hora de saída.            OPERACIONAL                        —
PCCONTROLEDEENTREGA         DATARETORNO          DATE                       Indica o data e hora de retorno.            OPERACIONAL                        —
PCCONTROLEDEENTREGA              NUMDOC  NUMBER(10,0)                          Indica o número do documento.            OPERACIONAL                        —
PCCONTROLEDEENTREGA            VALORDOC  NUMBER(12,2)                           Indica o valor do documento.            OPERACIONAL                        —
PCCONTROLEDEENTREGA          VALORFRETE  NUMBER(12,2)                               Indica o valor do frete.            OPERACIONAL                        —
PCCONTROLEDEENTREGA VALORFRETEADICIONAL  NUMBER(12,2)                     Indica o valor de frete adicional.            OPERACIONAL                        —
PCCONTROLEDEENTREGA  VALORCOMISSAOFRETE  NUMBER(12,2)          Indica o valor da comissão paga esta entrega.            OPERACIONAL                        —
PCCONTROLEDEENTREGA                 OBS VARCHAR2(200)                                  Indica a observações.            OPERACIONAL                        —
PCCONTROLEDEENTREGA       DTPAGCOMISSAO          DATE Indica quando a comissão foi paga para o profissional.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*