# 📊 Tabela: PCLOGTRANSFCARTEIRA

### Estrutura de Colunas e Restrições

             Tabela           Coluna  Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGTRANSFCARTEIRA CODTRANSFERENCIA   NUMBER(6,0)                      Código da transação de transferência    CHAVE PRIMÁRIA (PK)                        —
PCLOGTRANSFCARTEIRA  CODUSURANTERIOR   NUMBER(4,0)                                      Código do RCA antigo    CHAVE PRIMÁRIA (PK)                        —
PCLOGTRANSFCARTEIRA     CODUSURATUAL   NUMBER(4,0)                                       Código do RCA atual            OPERACIONAL                        —
PCLOGTRANSFCARTEIRA           CODCLI   NUMBER(6,0)                           Código do cliente a transferido            OPERACIONAL                        —
PCLOGTRANSFCARTEIRA           MOTIVO VARCHAR2(200)                                   Motivo da transferência            OPERACIONAL                        —
PCLOGTRANSFCARTEIRA       DTINCLUSAO          DATE            Data de inclusão no log, data de transferência            OPERACIONAL                        —
PCLOGTRANSFCARTEIRA    CODUSUARIOINC   NUMBER(8,0)            Código do usuário que realizou a transferência            OPERACIONAL                        —
PCLOGTRANSFCARTEIRA        DTESTORNO          DATE                          Data de estorno da transferência            OPERACIONAL                        —
PCLOGTRANSFCARTEIRA    CODUSUARIOEST   NUMBER(8,0) Código do usuário que realizou o estorno da transferência            OPERACIONAL                        —
PCLOGTRANSFCARTEIRA     ORIGEMTRANSF   VARCHAR2(1)                          Guarda a origem da transferencia            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*