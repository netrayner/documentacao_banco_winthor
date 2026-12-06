# 📊 Tabela: PCAUTORC

### Estrutura de Colunas e Restrições

  Tabela            Coluna Tipo/Tamanho                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAUTORC         NUMPEDIDO NUMBER(10,0)                                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAUTORC           TAXAFIN  NUMBER(8,4)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC              DATA         DATE                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC          CODPLPAG  NUMBER(4,0)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC           CODFUNC  NUMBER(8,0)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC         CONDVENDA  NUMBER(5,0)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC     LIBERALIMCRED  VARCHAR2(1)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC           LIMCRED NUMBER(12,2)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC        VLPENDENTE NUMBER(12,2)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC            CODCLI  NUMBER(6,0)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC           CODUSUR  NUMBER(6,0)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC      DTUTILIZACAO         DATE                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC CODFUNCUTILIZACAO  NUMBER(8,0)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC        VLLIBERADO NUMBER(18,6)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC  NUMPEDUTILIZACAO NUMBER(10,0)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC  LIBERARPORPEDIDO  VARCHAR2(2)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC     NUMPEDLIBERAR NUMBER(10,0)                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC  CODPLPAGLIBERADO  NUMBER(4,0)             Indica o código do plano de pagamento autorizado.            OPERACIONAL                        —
PCAUTORC               OBS VARCHAR2(80) Indica observação/motivo da autorização de limite de crédito.            OPERACIONAL                        —
PCAUTORC         ORIGEMPED  VARCHAR2(1)                                    Indica a origem do pedido.            OPERACIONAL                        —
PCAUTORC        DTMXSALTER         DATE                                                           Sem descrição            OPERACIONAL                        —
PCAUTORC     MELVLLIBERADO NUMBER(18,6)                                                           Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*