# 📊 Tabela: PCFILAMENSAGEM

### Estrutura de Colunas e Restrições

        Tabela              Coluna  Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILAMENSAGEM      QTREPROCESSADO   NUMBER(1,0)                                     Reprocessamento            OPERACIONAL                        —
PCFILAMENSAGEM          IDMENSAGEM  NUMBER(10,0) --usar a sequence dfseq_filamensagem pra gerar o id    CHAVE PRIMÁRIA (PK)                        —
PCFILAMENSAGEM       DATATRANSACAO          DATE                                   Data da transacao    CHAVE PRIMÁRIA (PK)                        —
PCFILAMENSAGEM           CODFILIAL   VARCHAR2(2)                                  --codigo da filial    CHAVE PRIMÁRIA (PK)                        —
PCFILAMENSAGEM            NUMCAIXA   NUMBER(4,0)                                     --numero do pdv    CHAVE PRIMÁRIA (PK)                        —
PCFILAMENSAGEM             NUMNOTA  NUMBER(10,0)                                   --numero do cupom            OPERACIONAL                        —
PCFILAMENSAGEM               SERIE   NUMBER(4,0)                                       --serie sefaz            OPERACIONAL                        —
PCFILAMENSAGEM          CHAVESEFAZ  VARCHAR2(44)                                     --chave da nota            OPERACIONAL                        —
PCFILAMENSAGEM           PROTOCOLO  VARCHAR2(20)                                         --protocolo            OPERACIONAL                        —
PCFILAMENSAGEM        CONTINGENCIA VARCHAR2(100)                        --indica contingencia ou nao            OPERACIONAL                        —
PCFILAMENSAGEM           IDEXTERNO VARCHAR2(100)            --id que o pdv ou a integracao vai gerar            OPERACIONAL                        —
PCFILAMENSAGEM              STATUS   NUMBER(1,0)                --status de processamento (mandar 0)            OPERACIONAL                        —
PCFILAMENSAGEM     QTPROCESSAMENTO   NUMBER(1,0)                     --qtd de vezes de processamento            OPERACIONAL                        —
PCFILAMENSAGEM       TIPODOCUMENTO   VARCHAR2(3)                              Indica o tipo de venda            OPERACIONAL                        —
PCFILAMENSAGEM        TIPOOPERACAO   VARCHAR2(5)                                   Indica a operação            OPERACIONAL                        —
PCFILAMENSAGEM            MENSAGEM          CLOB                     Campo relaciona ao xml da venda            OPERACIONAL                        —
PCFILAMENSAGEM        TIPOMENSAGEM   NUMBER(1,0)                                       --json ou xml            OPERACIONAL                        —
PCFILAMENSAGEM          CODIGOERRO   NUMBER(4,0)                                --se erro, preencher            OPERACIONAL                        —
PCFILAMENSAGEM DATAULTIMAALTERACAO          DATE                          --data da ultima alteracao            OPERACIONAL                        —
PCFILAMENSAGEM           PDVORIGEM  VARCHAR2(20)                                   PDV DE LANÇAMENTO            OPERACIONAL                        —
PCFILAMENSAGEM           IDWINTHOR VARCHAR2(100)               REPRESENTA O NUMTRANSVENDA OU NUMVALE            OPERACIONAL                        —
PCFILAMENSAGEM            SEQDOCTO  NUMBER(10,0)         CAMPO REPRESENTADO PARA INTEGRACAO CONSINCO            OPERACIONAL                        —
PCFILAMENSAGEM            TERMINAL VARCHAR2(100)                        Terminal que inseriu a linha            OPERACIONAL                        —
PCFILAMENSAGEM       DATADOCUMENTO          DATE                     Data de referencia do documento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*