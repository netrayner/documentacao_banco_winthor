# 📊 Tabela: PCDOCELETRONICO

### Estrutura de Colunas e Restrições

         Tabela                   Coluna   Tipo/Tamanho                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCELETRONICO             NUMTRANSACAO   NUMBER(10,0)                                             Número Transação.    CHAVE PRIMÁRIA (PK)                        —
PCDOCELETRONICO                MOVIMENTO    VARCHAR2(1)                            Tipo de NF(S - Saída,E - Entrada).    CHAVE PRIMÁRIA (PK)                        —
PCDOCELETRONICO                   XMLNFE           CLOB                                           Arquivo XML da NFe.            OPERACIONAL                        —
PCDOCELETRONICO                   XMLCTE           CLOB                                           Arquivo XML da CTe.            OPERACIONAL                        —
PCDOCELETRONICO                   XMLCCE           CLOB                                           Arquivo XML do Cce.            OPERACIONAL                        —
PCDOCELETRONICO                  XMLMDFE           CLOB                                          Arquivo XML do MDFe.            OPERACIONAL                        —
PCDOCELETRONICO               XMLNFECANC VARCHAR2(4000)                                      NC\tXML DE CANCELAMENTO.            OPERACIONAL                        —
PCDOCELETRONICO               XMLNFEINUT VARCHAR2(4000)                                     INC\tXML DE INUTILIZACAO.            OPERACIONAL                        —
PCDOCELETRONICO               XMLCTECANC VARCHAR2(4000)                                  XML DE CANCELAMENTO DOS CTEs            OPERACIONAL                        —
PCDOCELETRONICO                  XMLNFCE           CLOB                                                XML venda NFCE            OPERACIONAL                        —
PCDOCELETRONICO       XMLNFECANCELAMENTO           CLOB                                                           Sem descrição            OPERACIONAL                        —
PCDOCELETRONICO       XMLCTECANCELAMENTO           CLOB                                                           Sem descrição            OPERACIONAL                        —
PCDOCELETRONICO          XMLCTEDESACORDO           CLOB             XML do do evento de prestação de desacordo do Cte            OPERACIONAL                        —
PCDOCELETRONICO      XMLNFCECANCELAMENTO           CLOB                                      XML De cancelamento NFCE            OPERACIONAL                        —
PCDOCELETRONICO              XMLASSINADO           CLOB                     Arquivo XML Assinado de NF-e, CT-e, MDF-e            OPERACIONAL                        —
PCDOCELETRONICO XMLCTECOMPROVANTEENTREGA           CLOB               XML do evento de comprovante de entrega do CT-e            OPERACIONAL                        —
PCDOCELETRONICO               DTMXSALTER           DATE                                                           Sem descrição            OPERACIONAL                        —
PCDOCELETRONICO      XMLINSUCESSOENTREGA           CLOB            Contém o XML do Evento de Insucesso de Entrega CTE            OPERACIONAL                        —
PCDOCELETRONICO  XMLCANCINSUCESSOENTREGA           CLOB Guardar xml do evento de cancelamento de insucesso na entrega            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*