# 📊 Tabela: PCRETCONSCTEDESTINADO

### Estrutura de Colunas e Restrições

               Tabela         Coluna   Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRETCONSCTEDESTINADO         CODIGO   NUMBER(10,0) Código sequencial da tabela    CHAVE PRIMÁRIA (PK)                        —
PCRETCONSCTEDESTINADO      CODFILIAL    VARCHAR2(2)            Código da filial            OPERACIONAL                        —
PCRETCONSCTEDESTINADO         NUMCTE   NUMBER(10,0)               Número do CTe            OPERACIONAL                        —
PCRETCONSCTEDESTINADO       CHAVECTE   VARCHAR2(44)                Chave do CTe            OPERACIONAL                        —
PCRETCONSCTEDESTINADO            NSU   NUMBER(15,0)  Número do sequencial único            OPERACIONAL                        —
PCRETCONSCTEDESTINADO DATAREQUISICAO           DATE          Data da requisição            OPERACIONAL                        —
PCRETCONSCTEDESTINADO       AMBIENTE    VARCHAR2(1)             Ambiente do CTe            OPERACIONAL                        —
PCRETCONSCTEDESTINADO    SITUACAOCTE   NUMBER(10,0)             Situação do CTe            OPERACIONAL                        —
PCRETCONSCTEDESTINADO         IDLOTE   NUMBER(10,0)       Identificador do lote            OPERACIONAL                        —
PCRETCONSCTEDESTINADO      DESCRICAO VARCHAR2(1000)       Descrição do registro            OPERACIONAL                        —
PCRETCONSCTEDESTINADO     XMLRETORNO           CLOB     Xml de retorno da Sefaz            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*