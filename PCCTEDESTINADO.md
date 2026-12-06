# 📊 Tabela: PCCTEDESTINADO

### Estrutura de Colunas e Restrições

        Tabela               Coluna Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCTEDESTINADO               CODIGO NUMBER(10,0)      Código sequencial da tabela    CHAVE PRIMÁRIA (PK)                        —
PCCTEDESTINADO   DATARECEBDOCUMENTO         DATE Data de recebimento do documento            OPERACIONAL                        —
PCCTEDESTINADO            CODFILIAL  VARCHAR2(2)                 Código da filial            OPERACIONAL                        —
PCCTEDESTINADO                  NSU NUMBER(15,0)   Numero sequencial único do CTe            OPERACIONAL                        —
PCCTEDESTINADO           NUMEROLOTE NUMBER(10,0)                   Número do lote            OPERACIONAL                        —
PCCTEDESTINADO             CHAVECTE VARCHAR2(44)                     Chave do CTe            OPERACIONAL                        —
PCCTEDESTINADO          DATAEMISSAO         DATE                  Data de emissão            OPERACIONAL                        —
PCCTEDESTINADO DATAAUTORIZACAOSEFAZ         DATE     Data de autorização na Sefaz            OPERACIONAL                        —
PCCTEDESTINADO          DATAENTRADA         DATE           Data de entrada do CTe            OPERACIONAL                        —
PCCTEDESTINADO           VLTOTALCTE NUMBER(13,2)               Valor total do CTe            OPERACIONAL                        —
PCCTEDESTINADO             AMBIENTE  VARCHAR2(1)                  Ambiente do CTe            OPERACIONAL                        —
PCCTEDESTINADO           UFEMITENTE  VARCHAR2(2)            UF do emitente do CTe            OPERACIONAL                        —
PCCTEDESTINADO      CNPJCPFEMITENTE VARCHAR2(18)             CNPJ/CPF do emitente            OPERACIONAL                        —
PCCTEDESTINADO           IEEMITENTE VARCHAR2(14)            IE do emitente do CTe            OPERACIONAL                        —
PCCTEDESTINADO         NOMEEMITENTE VARCHAR2(60)          Nome do emitente do CTe            OPERACIONAL                        —
PCCTEDESTINADO     CNPJCPFREMETENTE VARCHAR2(18)     CNPJ/CPF do Remetente do CTe            OPERACIONAL                        —
PCCTEDESTINADO          IEREMETENTE VARCHAR2(14)           IE do remetente do CTe            OPERACIONAL                        —
PCCTEDESTINADO        NOMEREMETENTE VARCHAR2(60)         Nome do remetente do CTe            OPERACIONAL                        —
PCCTEDESTINADO     CNPJCPFEXPEDIDOR VARCHAR2(18)     CNPJ/CPF do expedidor do CTe            OPERACIONAL                        —
PCCTEDESTINADO          IEEXPEDIDOR VARCHAR2(14)           IE do expedidor do CTe            OPERACIONAL                        —
PCCTEDESTINADO        NOMEEXPEDIDOR VARCHAR2(60)         Nome do expedidor do CTe            OPERACIONAL                        —
PCCTEDESTINADO     CNPJCPFRECEBEDOR VARCHAR2(18)     CNPJ/CPF do recebedor do CTe            OPERACIONAL                        —
PCCTEDESTINADO          IERECEBEDOR VARCHAR2(14)           IE do recebedor do CTe            OPERACIONAL                        —
PCCTEDESTINADO       NOMEERECEBEDOR VARCHAR2(60)         Nome do recebedor do CTe            OPERACIONAL                        —
PCCTEDESTINADO  CNPJCPFDESTINATARIO VARCHAR2(18)  CNPJ/CPF do destinatário do CTe            OPERACIONAL                        —
PCCTEDESTINADO       IEDESTINATARIO VARCHAR2(14)        IE do destinatário do CTe            OPERACIONAL                        —
PCCTEDESTINADO     NOMEDESTINATARIO VARCHAR2(60)      Nome do destinatário do CTe            OPERACIONAL                        —
PCCTEDESTINADO  CNPJCPFTOMADOROUTRO VARCHAR2(18) CNPJ/CPF do tomador outro do CTe            OPERACIONAL                        —
PCCTEDESTINADO       IETOMADOROUTRO VARCHAR2(14)       IE do tomador outro do CTe            OPERACIONAL                        —
PCCTEDESTINADO     NOMETOMADOROUTRO VARCHAR2(60)     Nome do tomador outro do CTe            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*