# 📊 Tabela: PCEMAILNFEENVIADO

### Estrutura de Colunas e Restrições

           Tabela       Coluna   Tipo/Tamanho                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEMAILNFEENVIADO   DTINCLUSAO           DATE                     Data da inclusão do email na fila            OPERACIONAL                        —
PCEMAILNFEENVIADO      TIPOMOV    VARCHAR2(1)                                      Entrada ou Saida            OPERACIONAL                        —
PCEMAILNFEENVIADO NUMTRANSACAO   NUMBER(10,0)         Número da transação da nota no banco de dados            OPERACIONAL                        —
PCEMAILNFEENVIADO      NUMNOTA   NUMBER(10,0)                      Número da nota no banco de dados            OPERACIONAL                        —
PCEMAILNFEENVIADO DESTINATARIO   VARCHAR2(60)                         Nome do destinatário do email            OPERACIONAL                        —
PCEMAILNFEENVIADO       ORIGEM   VARCHAR2(60) Origem do email (Cliente, Transportadora, Redespacho)            OPERACIONAL                        —
PCEMAILNFEENVIADO        EMAIL  VARCHAR2(200)                                  E-mail a ser enviado            OPERACIONAL                        —
PCEMAILNFEENVIADO    CODFILIAL    VARCHAR2(2)                                Códifo da filial da NF            OPERACIONAL                        —
PCEMAILNFEENVIADO     CHAVENFE   VARCHAR2(44)                             Chave NF-e da nota fiscal            OPERACIONAL                        —
PCEMAILNFEENVIADO    TIPOENVIO    VARCHAR2(1)  Tipo do envio (E - Emissão / C - Cancelamento) da NF            OPERACIONAL                        —
PCEMAILNFEENVIADO     MENSAGEM VARCHAR2(1000)                       Mensagem sobre o envio do email            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*