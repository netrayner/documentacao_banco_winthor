# 📊 Tabela: PCSUPPLICLIENTE

### Estrutura de Colunas e Restrições

         Tabela                 Coluna  Tipo/Tamanho                                                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUPPLICLIENTE                 CODCLI  NUMBER(22,0)                                                                                               Código do cliente    CHAVE PRIMÁRIA (PK)                        —
PCSUPPLICLIENTE     ENVIARCLIENTSUPPLI   VARCHAR2(1)                                                   Indica se envia o cliente para a suppliercard ou não (S ou N)            OPERACIONAL                        —
PCSUPPLICLIENTE                QTDFUNC   VARCHAR2(5)                                                                                      Quantidade de funcionários            OPERACIONAL                        —
PCSUPPLICLIENTE             DTFUNDACAO          DATE                                                                                     Data de fundação da empresa            OPERACIONAL                        —
PCSUPPLICLIENTE            NOMECONTATO  VARCHAR2(40)                                                                                      Nome do contato na empresa            OPERACIONAL                        —
PCSUPPLICLIENTE            FATURMENSAL   NUMBER(9,2)                                                                                              Faturamento mensal            OPERACIONAL                        —
PCSUPPLICLIENTE       DTPRIMEIRACOMPRA          DATE                                                                              Data da primeira compra do cliente            OPERACIONAL                        —
PCSUPPLICLIENTE            TIPOCLIENTE   VARCHAR2(4)                                                              Tipo do cliente, conforme cadastro na suppliercard            OPERACIONAL                        —
PCSUPPLICLIENTE          EMAILRESPOSTA  VARCHAR2(50)                                                                                               Email de resposta            OPERACIONAL                        —
PCSUPPLICLIENTE                  SOCIO  VARCHAR2(40)                                                                Nome de um dos sócios cadastrados na rotina 3312            OPERACIONAL                        —
PCSUPPLICLIENTE          DTENVIOSUPPLI          DATE                                                              Data que o cliente foi enviado para a suppliercard            OPERACIONAL                        —
PCSUPPLICLIENTE       DTINCLUSAOSUPPLI          DATE                                                                     Data de inclusão do cliente na suppliercard            OPERACIONAL                        —
PCSUPPLICLIENTE             DTULTALTER          DATE                                                                        Data de última alteração na suppliercard            OPERACIONAL                        —
PCSUPPLICLIENTE       DTBLOQUEIOSUPPLI          DATE                                                             Data em que o cliente foi bloqueado na suppliercard            OPERACIONAL                        —
PCSUPPLICLIENTE     VLRLLIMITESUGERIDO   NUMBER(9,2)                                                                              Valor de sugestão para novo limite            OPERACIONAL                        —
PCSUPPLICLIENTE   VLRSALDOABERTOSUPPLI  NUMBER(11,2)                                                                        Valor do saldo em aberto na suppliercard            OPERACIONAL                        —
PCSUPPLICLIENTE           STATUSSUPPLI  VARCHAR2(25) "Status do cliente na SupplierCard (0=Ativo, 1=Bloqueado por r. Crédito, 2=Bloqueado por Atraso, 3=Cancelado)"             OPERACIONAL                        —
PCSUPPLICLIENTE              NUMCARTAO  VARCHAR2(14)                                                                                   Número do cartão Suppliercard            OPERACIONAL                        —
PCSUPPLICLIENTE             OBSRETORNO VARCHAR2(100)                                                             Observação do retorno da análise de crédito (UPRET)            OPERACIONAL                        —
PCSUPPLICLIENTE      DTAPROVACAOCARTAO          DATE                                                                                     Data de aprovação do cartão            OPERACIONAL                        —
PCSUPPLICLIENTE       DTULTALTERCADCLI          DATE                                                  Define a data da ultima alteração no Cadastro do Cliente (302)            OPERACIONAL                        —
PCSUPPLICLIENTE LIMITECREDDISPONSUPPLI  NUMBER(12,2)                                                                    Limite de crédito disponivel na suppliercard            OPERACIONAL                        —
PCSUPPLICLIENTE           CODMOTIVOREJ   VARCHAR2(3)                                                                                    Código do motivo de rejeição            OPERACIONAL                        —
PCSUPPLICLIENTE LIMITECOMPRADISPONIVEL  NUMBER(12,2)                                                                                     Limite de compas disponível            OPERACIONAL                        —
PCSUPPLICLIENTE             DIASATRASO   NUMBER(5,0)                                                                                                  Dias de atraso            OPERACIONAL                        —
PCSUPPLICLIENTE    CODIGOFILIALWINTHOR   VARCHAR2(2)                                                                                     Código da filial do winthor            OPERACIONAL                        —
PCSUPPLICLIENTE            EMERGENCIAL   VARCHAR2(1)                                                                                           Limite é emergencial?            OPERACIONAL                        —
PCSUPPLICLIENTE    ENVIARCLIENTESUPPLI   VARCHAR2(1)                                                           Indica se envia o cliente para d+cred ou não (S ou N)            OPERACIONAL                        —
PCSUPPLICLIENTE             DTMXSALTER          DATE                                                                                                             Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*