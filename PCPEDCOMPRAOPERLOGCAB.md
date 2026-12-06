# 📊 Tabela: PCPEDCOMPRAOPERLOGCAB

### Estrutura de Colunas e Restrições

               Tabela                Coluna  Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDCOMPRAOPERLOGCAB                NUMPED  NUMBER(15,0)                               Número do Pedido    CHAVE PRIMÁRIA (PK)                        —
PCPEDCOMPRAOPERLOGCAB                 DTPED          DATE                                 Data do Pedido            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGCAB             CODFORNEC   NUMBER(6,0)                           Código do Fornecedor            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGCAB             CODFILIAL   VARCHAR2(2)                               Código da Filial            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGCAB            CODUSUARIO   NUMBER(8,0)                       Matrícula do Funcionário            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGCAB           INTEGRADORA   NUMBER(6,0)                          Código da Integradora            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGCAB              SITUACAO   VARCHAR2(1)                                       Situação            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGCAB           DTGERARQPED          DATE                     Dt. Geração Arquivo Pedido            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGCAB            ARQUIVOPED VARCHAR2(200)                            Nome Arquivo Pedido            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGCAB NUMTRANSVENDAORIGINAL  NUMBER(10,0)          Número da transação de venda original            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGCAB        NUMPEDORIGINAL  NUMBER(10,0)                      Número do Pedido Original            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGCAB     ENVIAPREPEDIDOAPI   VARCHAR2(1)                    Envia Pré-Pedido para a API            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGCAB            MODALIDADE   VARCHAR2(1) Modalidade do Pedido (C - Compra ou V - Venda)            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGCAB         CODSERVICOEDI   NUMBER(6,0)                       Código do Serviço de EDI            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*