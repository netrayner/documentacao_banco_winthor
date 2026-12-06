# 📊 Tabela: PCLOGAUTORC

### Estrutura de Colunas e Restrições

     Tabela            Coluna Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGAUTORC         NUMPEDIDO NUMBER(10,0)                          Nº Pedido    CHAVE PRIMÁRIA (PK)                        —
PCLOGAUTORC           TAXAFIN  NUMBER(8,4)                      não utilizado            OPERACIONAL                        —
PCLOGAUTORC              DATA         DATE                      Data inclusão            OPERACIONAL                        —
PCLOGAUTORC          CODPLPAG  NUMBER(4,0)             Código forma pagamento            OPERACIONAL                        —
PCLOGAUTORC           CODFUNC  NUMBER(8,0)              Código do funcionário            OPERACIONAL                        —
PCLOGAUTORC         CONDVENDA  NUMBER(5,0)                  Condição da venda            OPERACIONAL                        —
PCLOGAUTORC     LIBERALIMCRED  VARCHAR2(1)             Liberar limite credito            OPERACIONAL                        —
PCLOGAUTORC           LIMCRED NUMBER(12,2)                  Limite do credito            OPERACIONAL                        —
PCLOGAUTORC        VLPENDENTE NUMBER(12,2)                     Valor Pendente            OPERACIONAL                        —
PCLOGAUTORC            CODCLI  NUMBER(6,0)                  Código do cliente            OPERACIONAL                        —
PCLOGAUTORC           CODUSUR  NUMBER(6,0)                  Código do usuário            OPERACIONAL                        —
PCLOGAUTORC      DTUTILIZACAO         DATE                    Data utilização            OPERACIONAL                        —
PCLOGAUTORC CODFUNCUTILIZACAO  NUMBER(8,0) Código do funcionário que utilizou            OPERACIONAL                        —
PCLOGAUTORC        VLLIBERADO NUMBER(18,6)                     Valor liberado            OPERACIONAL                        —
PCLOGAUTORC  NUMPEDUTILIZACAO NUMBER(10,0)         Número do pedido utilizado            OPERACIONAL                        —
PCLOGAUTORC  LIBERARPORPEDIDO  VARCHAR2(2)                 Liberar por pedido            OPERACIONAL                        —
PCLOGAUTORC     NUMPEDLIBERAR NUMBER(10,0)         Número do pedido a liberar            OPERACIONAL                        —
PCLOGAUTORC  CODPLPAGLIBERADO  NUMBER(4,0)    Código forma pagamento liberado            OPERACIONAL                        —
PCLOGAUTORC               OBS VARCHAR2(80)                         Observação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*