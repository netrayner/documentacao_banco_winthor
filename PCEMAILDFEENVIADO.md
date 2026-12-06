# 📊 Tabela: PCEMAILDFEENVIADO

### Estrutura de Colunas e Restrições

           Tabela       Coluna   Tipo/Tamanho                                                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEMAILDFEENVIADO NUMTRANSACAO   NUMBER(10,0)                                                                  Número de transação do DFe    CHAVE PRIMÁRIA (PK)                        —
PCEMAILDFEENVIADO      TIPOMOV    VARCHAR2(1)                                                             Flag de Entrada ou Saída(E e S)    CHAVE PRIMÁRIA (PK)                        —
PCEMAILDFEENVIADO    CODFILIAL    VARCHAR2(2)                                                                     Código da filial do DFe            OPERACIONAL                        —
PCEMAILDFEENVIADO      TIPODOC    VARCHAR2(4)                                                      Tipo do documento(NFe, CTe, CCe, MDFe)            OPERACIONAL                        —
PCEMAILDFEENVIADO    TIPOENVIO    VARCHAR2(1)                                       Tipo do envio (E - Emissão / C - Cancelamento) do DFe    CHAVE PRIMÁRIA (PK)                        —
PCEMAILDFEENVIADO        EMAIL   VARCHAR2(80)                                                                      E-mail do destinatário    CHAVE PRIMÁRIA (PK)                        —
PCEMAILDFEENVIADO      NUMNOTA   VARCHAR2(10)                                                                               Número do DFe            OPERACIONAL                        —
PCEMAILDFEENVIADO     CHAVEDFE   VARCHAR2(55)                                                                                Chave do DFe            OPERACIONAL                        —
PCEMAILDFEENVIADO DESTINATARIO  VARCHAR2(100)                                                              Nome do destinatário do e-mail            OPERACIONAL                        —
PCEMAILDFEENVIADO       ORIGEM   VARCHAR2(60)                                      Origem do e-mail (Cliente, Transportadora, Redespacho)            OPERACIONAL                        —
PCEMAILDFEENVIADO   PROCESSADO    VARCHAR2(1) Utilizado para controle de envio de e-mail (S - PROCESSANDO, N - REGISTRO LIVRE PARA ENVIO)            OPERACIONAL                        —
PCEMAILDFEENVIADO     MENSAGEM VARCHAR2(1000)                                                            Mensagem sobre o envio do e-mail            OPERACIONAL                        —
PCEMAILDFEENVIADO   DTINCLUSAO           DATE                                                          Data da inclusão do e-mail na fila            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*