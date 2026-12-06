# 📊 Tabela: PCVENDAGIFTCARDECF

### Estrutura de Colunas e Restrições

            Tabela             Coluna  Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVENDAGIFTCARDECF          NUMPEDECF  NUMBER(10,0)            Número do pedido do caixa.            OPERACIONAL                        —
PCVENDAGIFTCARDECF           NUMCAIXA   NUMBER(4,0)                      Número do caixa.            OPERACIONAL                        —
PCVENDAGIFTCARDECF      NUMSERIEEQUIP  VARCHAR2(30) Número de série da impressora fiscal.    CHAVE PRIMÁRIA (PK)                        —
PCVENDAGIFTCARDECF               DATA          DATE                        Data da venda.    CHAVE PRIMÁRIA (PK)                        —
PCVENDAGIFTCARDECF          CODFUNCCX   NUMBER(8,0)                   Código do operador.            OPERACIONAL                        —
PCVENDAGIFTCARDECF             NUMCOO   NUMBER(8,0)                        Número do COO.    CHAVE PRIMÁRIA (PK)                        —
PCVENDAGIFTCARDECF             CODCLI   NUMBER(6,0)                    Código do cliente.            OPERACIONAL                        —
PCVENDAGIFTCARDECF              VALOR  NUMBER(16,3)                       Valor da venda.            OPERACIONAL                        —
PCVENDAGIFTCARDECF        NUMGIFTCARD  NUMBER(25,0)            Número do cartão giftcard.    CHAVE PRIMÁRIA (PK)                        —
PCVENDAGIFTCARDECF      NUMTRANSVENDA  NUMBER(10,0)         Número da transação de venda.            OPERACIONAL                        —
PCVENDAGIFTCARDECF          EXPORTADO   VARCHAR2(1)                Controle de exportação            OPERACIONAL                        —
PCVENDAGIFTCARDECF       DTEXPORTACAO          DATE                   Data de exportação.            OPERACIONAL                        —
PCVENDAGIFTCARDECF         ASSINATURA VARCHAR2(255)                 Assinatura da rotina.            OPERACIONAL                        —
PCVENDAGIFTCARDECF NUMFECHAMENTOMOVCX  NUMBER(10,0)                  Numero de fechamento            OPERACIONAL                        —
PCVENDAGIFTCARDECF      DTMOVIMENTOCX          DATE                    Data de fechamento            OPERACIONAL                        —
PCVENDAGIFTCARDECF            CODUSUR   NUMBER(4,0)                Código do RCA da venda            OPERACIONAL                        —
PCVENDAGIFTCARDECF          NUMPEDHUB  VARCHAR2(50)           Identificador do pedido Web            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*