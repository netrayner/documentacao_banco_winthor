# 📊 Tabela: PCCOMPLEMENTONFCE

### Estrutura de Colunas e Restrições

           Tabela                 Coluna  Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMPLEMENTONFCE               AMBIENTE   VARCHAR2(1)       Ambiente emissão NFCe            OPERACIONAL                        —
PCCOMPLEMENTONFCE              CHAVENFCE  VARCHAR2(50)                  Chave NFCe            OPERACIONAL                        —
PCCOMPLEMENTONFCE              CODFILIAL   VARCHAR2(2)               Codigo Filial            OPERACIONAL                        —
PCCOMPLEMENTONFCE              CODSTATUS   NUMBER(4,0)               Codigo Status            OPERACIONAL                        —
PCCOMPLEMENTONFCE                   DATA          DATE                        Data            OPERACIONAL                        —
PCCOMPLEMENTONFCE              EXPORTADO   VARCHAR2(1)                   Exportado            OPERACIONAL                        —
PCCOMPLEMENTONFCE               MENSAGEM VARCHAR2(250)               Mensagem NFCe            OPERACIONAL                        —
PCCOMPLEMENTONFCE               NUMCAIXA   NUMBER(6,0)             Numero do Caixa            OPERACIONAL                        —
PCCOMPLEMENTONFCE         NUMCAIXAFISCAL   NUMBER(6,0) Num de Serie e Caixa Fiscal            OPERACIONAL                        —
PCCOMPLEMENTONFCE                NUMNOTA  NUMBER(10,0)              Numero da Nota            OPERACIONAL                        —
PCCOMPLEMENTONFCE              NUMPEDECF  NUMBER(10,0)               Numerador ECF            OPERACIONAL                        —
PCCOMPLEMENTONFCE               OPERACAO   VARCHAR2(2)     Operacao do complemento            OPERACIONAL                        —
PCCOMPLEMENTONFCE          PROTOCOLONFCE  VARCHAR2(50)       Protocolo autorizacao            OPERACIONAL                        —
PCCOMPLEMENTONFCE DTHORAAUTORIZACAOSEFAZ          DATE  Data e hora de autorizacao            OPERACIONAL                        —
PCCOMPLEMENTONFCE                XMLNFCE          CLOB              XML venda NFCE            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*