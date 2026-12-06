# 📊 Tabela: PCVENDAGIFTCARD

### Estrutura de Colunas e Restrições

         Tabela             Coluna  Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVENDAGIFTCARD          NUMPEDECF  NUMBER(10,0)                 Numero do pedido            OPERACIONAL                        —
PCVENDAGIFTCARD           NUMCAIXA   NUMBER(4,0)                  Número do Caixa            OPERACIONAL                        —
PCVENDAGIFTCARD      NUMSERIEEQUIP  VARCHAR2(30)   Número de série do equipamento            OPERACIONAL                        —
PCVENDAGIFTCARD               DATA          DATE                    Data da venda    CHAVE PRIMÁRIA (PK)                        —
PCVENDAGIFTCARD          CODFUNCCX   NUMBER(8,0) Codigo do funcionário que vendeu            OPERACIONAL                        —
PCVENDAGIFTCARD             NUMCOO   NUMBER(8,0)     Número de COO do comprovante            OPERACIONAL                        —
PCVENDAGIFTCARD             CODCLI   NUMBER(6,0)                Código do Cliente            OPERACIONAL                        —
PCVENDAGIFTCARD              VALOR  NUMBER(16,3)                   Valor da venda            OPERACIONAL                        —
PCVENDAGIFTCARD        NUMGIFTCARD  NUMBER(25,0)       Número do cartão Gift Card    CHAVE PRIMÁRIA (PK)                        —
PCVENDAGIFTCARD      NUMTRANSVENDA  NUMBER(10,0)     Número de transação de Venda            OPERACIONAL                        —
PCVENDAGIFTCARD          EXPORTADO   VARCHAR2(1)             Status da exportação            OPERACIONAL                        —
PCVENDAGIFTCARD       DTEXPORTACAO          DATE               Data da exportação            OPERACIONAL                        —
PCVENDAGIFTCARD         ASSINATURA VARCHAR2(255)         Hash do arquivo de venda            OPERACIONAL                        —
PCVENDAGIFTCARD NUMFECHAMENTOMOVCX  NUMBER(10,0)             Numero de fechamento            OPERACIONAL                        —
PCVENDAGIFTCARD      DTMOVIMENTOCX          DATE               Data de fechamento            OPERACIONAL                        —
PCVENDAGIFTCARD            CODUSUR   NUMBER(4,0)           Código do RCA da venda            OPERACIONAL                        —
PCVENDAGIFTCARD          NUMPEDHUB  VARCHAR2(50)      Identificador do pedido Web            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*