# 📊 Tabela: PCCLIREFFV

### Estrutura de Colunas e Restrições

    Tabela           Coluna   Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCLIREFFV        IMPORTADO    NUMBER(1,0)           Flag de importação do pedido            OPERACIONAL                        —
PCCLIREFFV           CGCCLI   VARCHAR2(18)                     cgc/Cpf do cliente    CHAVE PRIMÁRIA (PK)                        —
PCCLIREFFV           CODREF    NUMBER(2,0) sequencial para referencia por cliente    CHAVE PRIMÁRIA (PK)                        —
PCCLIREFFV           CODCLI    NUMBER(6,0)                      Codigo do cliente            OPERACIONAL                        —
PCCLIREFFV         EMPREFER   VARCHAR2(40)                     nome da referencia            OPERACIONAL                        —
PCCLIREFFV         TELREFER   VARCHAR2(13)                 Telefone da referencia            OPERACIONAL                        —
PCCLIREFFV     CONTATOREFER   VARCHAR2(40)                  Contato da referencia            OPERACIONAL                        —
PCCLIREFFV     LIMCREDREFER   NUMBER(14,2)                      Limite de credito            OPERACIONAL                        —
PCCLIREFFV  DTCADASTROREFER           DATE         Data de cadastro da referencia            OPERACIONAL                        —
PCCLIREFFV   DTULTCOMPREFER           DATE                  Data da ultima compra            OPERACIONAL                        —
PCCLIREFFV   VLULTCOMPREFER   NUMBER(14,2)                 Valor da ultima compra            OPERACIONAL                        —
PCCLIREFFV              OBS   VARCHAR2(80)                             Observação            OPERACIONAL                        —
PCCLIREFFV DTMAIORCOMPREFER           DATE                   Data da maior compra            OPERACIONAL                        —
PCCLIREFFV VLMAIORCOMPREFER   NUMBER(14,2)                  Valor da maior compra            OPERACIONAL                        —
PCCLIREFFV      CODCOBREFER    VARCHAR2(4)                     Codigo de cobrança            OPERACIONAL                        —
PCCLIREFFV    OBSERVACAO_PC VARCHAR2(4000)         Mensagem de retorno da package            OPERACIONAL                        —
PCCLIREFFV       DTINCLUSAO           DATE Data de inclusão do registro na tabela            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*