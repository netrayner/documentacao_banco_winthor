# 📊 Tabela: PCCOMPROVANTEENTREGACTE

### Estrutura de Colunas e Restrições

                 Tabela                 Coluna  Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMPROVANTEENTREGACTE                 NUMSEQ   NUMBER(3,0)                  Número de sequencia dos eventos    CHAVE PRIMÁRIA (PK)                        —
PCCOMPROVANTEENTREGACTE           NUMTRANSACAO  NUMBER(16,0)                       Número de transação do CTe    CHAVE PRIMÁRIA (PK)                        —
PCCOMPROVANTEENTREGACTE               CHAVENFE  VARCHAR2(45)                           Chave de acesso da Nfe            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE          DTHORAENTREGA          DATE          Data e hora que foi realizada a entrega            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE           DOCRECEBEDOR  VARCHAR2(20)             Documento do recebedor da mercadoria            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE          NOMERECEBEDOR  VARCHAR2(60)                  Nome do recebedor da mercadoria            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE               LATITUDE  VARCHAR2(20)         Latitude de onde foi realizada a entrega            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE              LONGITUDE  VARCHAR2(20)        Longitude de onde foi realizada a entrega            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE                 IMAGEM          CLOB                 Imagem do comprovante de entrega            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE            HASHENTREGA          CLOB                   Hash do comprovante de entrega            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE          DTHASHENTREGA          DATE                   Data e hora da geração do hash            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE              CODSTATUS  NUMBER(10,0)              Código do status do envio do evento            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE             DESCSTATUS VARCHAR2(255)           Descrição do status do envio do evento            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE           CODMOTORISTA   NUMBER(8,0)                   Código do motorista da entrega            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE          IDENTIFICADOR  VARCHAR2(60)       Identificador único para o envio do evento    CHAVE PRIMÁRIA (PK)                        —
PCCOMPROVANTEENTREGACTE            PROTOCOLOCE  VARCHAR2(20)    Numero do protocolo do comprovante de entrega            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE             TIPOEVENTO   VARCHAR2(2)       Tipo de evento de entrega do CTe (SU e IN)            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE      NTENTATIVAENTREGA   NUMBER(3,0)                   Número da tentativa de entrega            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE        MOTIVOINSUCESSO   VARCHAR2(1)               Motivo do insucesso: 1, 2, 3 ou 4.            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE JUSTIFICATIVAINSUCESSO VARCHAR2(250)                     Justificativa da não entrega            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE     PROTOCOLOINSUCESSO  VARCHAR2(20)                Protocolo do evento de Insucesso.            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE      DTCANCELINSUCESSO          DATE      Data de cancelamento do evento de Insucesso            OPERACIONAL                        —
PCCOMPROVANTEENTREGACTE PROTOCOLOCANCINSUCESSO  VARCHAR2(20) Protocolo de cancelamento do evento de Insucesso            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*