# 📊 Tabela: PCOFERTAPROGRAMADAC

### Estrutura de Colunas e Restrições

             Tabela              Coluna Tipo/Tamanho                                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCOFERTAPROGRAMADAC           CODFILIAL  VARCHAR2(2)                                                      Código da Filial.            OPERACIONAL                        —
PCOFERTAPROGRAMADAC           CODOFERTA  NUMBER(6,0)                                                      Código da Oferta.    CHAVE PRIMÁRIA (PK)                        —
PCOFERTAPROGRAMADAC          DESCOFERTA VARCHAR2(60)                                                   Descrição da Oferta.            OPERACIONAL                        —
PCOFERTAPROGRAMADAC           DTINICIAL         DATE                                                          Data Inicial.            OPERACIONAL                        —
PCOFERTAPROGRAMADAC             DTFINAL         DATE                                                            Data Final.            OPERACIONAL                        —
PCOFERTAPROGRAMADAC            DTCANCEL         DATE                                                     Data Cancelamento.            OPERACIONAL                        —
PCOFERTAPROGRAMADAC        MOTIVOCANCEL VARCHAR2(80)                                                   Motivo Cancelamento.            OPERACIONAL                        —
PCOFERTAPROGRAMADAC       CODFUNCCANCEL  NUMBER(8,0)                                       Código Funcionário Cancelamento.            OPERACIONAL                        —
PCOFERTAPROGRAMADAC              DTORIG         DATE                                                           Data Origem.            OPERACIONAL                        —
PCOFERTAPROGRAMADAC         CODFUNCORIG  NUMBER(8,0)                                             Código Funcionário Origem.            OPERACIONAL                        —
PCOFERTAPROGRAMADAC      DTULTALTOFERTA         DATE                                      Data última alteraçãdo na oferta.            OPERACIONAL                        —
PCOFERTAPROGRAMADAC       CODFUNCULTALT  NUMBER(8,0)                                Código Funcionário da última alteração.            OPERACIONAL                        —
PCOFERTAPROGRAMADAC         HORAINICIAL         DATE                                                     Hora inicio oferta            OPERACIONAL                        —
PCOFERTAPROGRAMADAC           HORAFINAL         DATE                                                      Hora final oferta            OPERACIONAL                        —
PCOFERTAPROGRAMADAC      VALIDACONVENIO  VARCHAR2(1)                                    Verificar se é valido para convênio            OPERACIONAL                        —
PCOFERTAPROGRAMADAC       CODTIPOOFERTA  NUMBER(6,0)                                               Código do tipo da oferta            OPERACIONAL                        —
PCOFERTAPROGRAMADAC     CODOFERTAORIGEM  NUMBER(6,0) Define o código da oferta origem que foi replicada para outras filiais            OPERACIONAL                        —
PCOFERTAPROGRAMADAC      CODPRECOOFERTA  NUMBER(6,0)                                              Código do preço de oferta            OPERACIONAL                        —
PCOFERTAPROGRAMADAC    PRIORIDADEOFERTA  NUMBER(2,0)                                                 Pedido a ser cancelado            OPERACIONAL                        —
PCOFERTAPROGRAMADAC CODFILIALINTEGRACAO  NUMBER(3,0)                                         Código da Filial de Integração            OPERACIONAL                        —
PCOFERTAPROGRAMADAC           DTALTERC5 TIMESTAMP(6)                                                      Data de alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*