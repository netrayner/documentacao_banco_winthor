# 📊 Tabela: PCDIVINVENT

### Estrutura de Colunas e Restrições

     Tabela            Coluna Tipo/Tamanho                                                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDIVINVENT         NUMINVENT  NUMBER(8,0)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT           CODPROD  NUMBER(6,0)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT                QT NUMBER(20,8)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT             DTVAL         DATE                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT     DTATUALIZACAO         DATE                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT       CODENDERECO NUMBER(10,0)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT             QTDIV NUMBER(20,8)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT   QTESTENDERECADA NUMBER(20,8)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT          QTESTGER NUMBER(20,8)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT    DTPENULTIMOINV         DATE                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT          CUSTOREP NUMBER(18,6)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT         CODFILIAL  VARCHAR2(2)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT          CUSTOFIN NUMBER(18,6)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT         CUSTOCONT NUMBER(18,6)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT          QTRESERV NUMBER(22,8)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT         CUSTOREAL NUMBER(18,6)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT           LEGENDA  NUMBER(4,0)                                                                                      Sem descrição            OPERACIONAL                        —
PCDIVINVENT       QTENDAVARIA NUMBER(20,8)                                                                    Quantidade de avaria.            OPERACIONAL                        —
PCDIVINVENT      QTENDEXCESSO NUMBER(20,8)                                                                   Quantidade de excesso.            OPERACIONAL                        —
PCDIVINVENT        QTENDCROSS NUMBER(20,8)                                                              Quantidade de crossdocking.            OPERACIONAL                        —
PCDIVINVENT        QTENDFALTA NUMBER(20,8)                                                                     Quantidade de falta.            OPERACIONAL                        —
PCDIVINVENT          QTAVARIA NUMBER(20,6)                     Quantidade de avaria para cada produto na atualização do inventario.            OPERACIONAL                        —
PCDIVINVENT        QTENDSTAGE NUMBER(20,8) Quantida do produto que estava em endereço de stage no momento da atualização gerencial.            OPERACIONAL                        —
PCDIVINVENT VERSAOATUALIZACAO    NVARCHAR2                                                                    VERSÃO DA ATUALIZAÇÃO            OPERACIONAL                        —
PCDIVINVENT ROTINAATUALIZACAO  NUMBER(6,0)                                                                    ROTINA DA ATUALIZAÇÃO            OPERACIONAL                        —
PCDIVINVENT   FILIALGESTAOWMS  VARCHAR2(2)                                                                  Filial de Gestão do WMS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*