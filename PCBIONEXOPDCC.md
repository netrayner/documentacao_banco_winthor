# 📊 Tabela: PCBIONEXOPDCC

### Estrutura de Colunas e Restrições

       Tabela                 Coluna   Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBIONEXOPDCC                 ID_PDC   NUMBER(10,0)                   Número da cotação    CHAVE PRIMÁRIA (PK)                        —
PCBIONEXOPDCC             TITULO_PDC  VARCHAR2(100)                   Título da cotação            OPERACIONAL                        —
PCBIONEXOPDCC        DATA_VENCIMENTO           DATE                  Data de vencimento            OPERACIONAL                        —
PCBIONEXOPDCC        HORA_VENCIMENTO           DATE                  hora de vencimento            OPERACIONAL                        —
PCBIONEXOPDCC          NOME_HOSPITAL  VARCHAR2(100)                     Nome do cliente            OPERACIONAL                        —
PCBIONEXOPDCC          CNPJ_HOSPITAL   VARCHAR2(20)                     CNPJ do cliente            OPERACIONAL                        —
PCBIONEXOPDCC                CONTATO  VARCHAR2(100)                  Contato do cliente            OPERACIONAL                        —
PCBIONEXOPDCC     ID_FORMA_PAGAMENTO   NUMBER(10,0)        Código da forma de pagamento            OPERACIONAL                        —
PCBIONEXOPDCC        FORMA_PAGAMENTO  VARCHAR2(100)     Descrição da forma de pagamento            OPERACIONAL                        —
PCBIONEXOPDCC             OBSERVACAO VARCHAR2(4000)               Observação da cotação            OPERACIONAL                        —
PCBIONEXOPDCC                  TERMO  VARCHAR2(200)                    Termo da cotação            OPERACIONAL                        —
PCBIONEXOPDCC        TERMO_CONDICOES VARCHAR2(4000)       Condições do termo da cotação            OPERACIONAL                        —
PCBIONEXOPDCC       ENDERECO_ENTREGA  VARCHAR2(150)                 Endereço de entrega            OPERACIONAL                        —
PCBIONEXOPDCC FATURAMENTO_MINIMO_ENV   NUMBER(12,6)         Valor do faturamento mínimo            OPERACIONAL                        —
PCBIONEXOPDCC      PRAZO_ENTREGA_ENV    NUMBER(3,0)                    Prazo de entrega            OPERACIONAL                        —
PCBIONEXOPDCC  VALIDADE_PROPOSTA_ENV           DATE        Data de validade da proposta            OPERACIONAL                        —
PCBIONEXOPDCC ID_FORMA_PAGAMENTO_ENV   NUMBER(10,0) Identificação da forma de pagamento            OPERACIONAL                        —
PCBIONEXOPDCC              FRETE_ENV    VARCHAR2(3)                               Frete            OPERACIONAL                        —
PCBIONEXOPDCC        OBSERVACOES_ENV VARCHAR2(3000)              Observações da cotação            OPERACIONAL                        —
PCBIONEXOPDCC             MSGULT_ENV VARCHAR2(4000)             Última mensagem enviava            OPERACIONAL                        —
PCBIONEXOPDCC              CODFILIAL    VARCHAR2(2)                    Código da filial            OPERACIONAL                        —
PCBIONEXOPDCC           DTIMPORTACAO           DATE                  Data de importação            OPERACIONAL                        —
PCBIONEXOPDCC          DTCONFIRMACAO           DATE                 Data de confirmação            OPERACIONAL                        —
PCBIONEXOPDCC                 CODCLI    NUMBER(6,0)                   Código do cliente            OPERACIONAL                        —
PCBIONEXOPDCC                CODUSUR    NUMBER(4,0)                   Código do usuário            OPERACIONAL                        —
PCBIONEXOPDCC                     UF    VARCHAR2(2)                  Unidade Federativa            OPERACIONAL                        —
PCBIONEXOPDCC                 NUMPED   NUMBER(10,0)                    Número do pedido            OPERACIONAL                        —
PCBIONEXOPDCC              NUMPEDRCA   NUMBER(10,0)         Número do pedido da cotação            OPERACIONAL                        —
PCBIONEXOPDCC                 STATUS    VARCHAR2(1)                    Status do pedido            OPERACIONAL                        —
PCBIONEXOPDCC              DTENTREGA           DATE                     Data de entrega            OPERACIONAL                        —
PCBIONEXOPDCC            OBSENTREGA1   VARCHAR2(75)               Observação de entrega            OPERACIONAL                        —
PCBIONEXOPDCC            OBSENTREGA2   VARCHAR2(75)               Observação de entrega            OPERACIONAL                        —
PCBIONEXOPDCC            OBSENTREGA3   VARCHAR2(75)               Observação de entrega            OPERACIONAL                        —
PCBIONEXOPDCC            OBSENTREGA4   VARCHAR2(75)               Observação de entrega            OPERACIONAL                        —
PCBIONEXOPDCC     DATACANCELRESPOSTA           DATE Cancelamento de resposta de cotação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*