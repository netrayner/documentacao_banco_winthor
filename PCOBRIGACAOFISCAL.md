# 📊 Tabela: PCOBRIGACAOFISCAL

### Estrutura de Colunas e Restrições

           Tabela                   Coluna   Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCOBRIGACAOFISCAL             CODOBRFISCAL    NUMBER(6,0)                       Codigo obrigação fiscal    CHAVE PRIMÁRIA (PK)                        —
PCOBRIGACAOFISCAL            DESCOBRFISCAL   VARCHAR2(60)                 Descricao da obrigação fiscal            OPERACIONAL                        —
PCOBRIGACAOFISCAL                     TIPO    VARCHAR2(1)                             Tipo da obrgiação            OPERACIONAL                        —
PCOBRIGACAOFISCAL                       UF    VARCHAR2(2)                                            UF            OPERACIONAL                        —
PCOBRIGACAOFISCAL                CODCIDADE    NUMBER(6,0)                           Cidade da obrigação            OPERACIONAL                        —
PCOBRIGACAOFISCAL         CONSIDERADIAUTIL    VARCHAR2(1)                       Obrigação em dias uteis            OPERACIONAL                        —
PCOBRIGACAOFISCAL      CONSIDERASABADOUTIL    VARCHAR2(1)                Considera sabado como dia util            OPERACIONAL                        —
PCOBRIGACAOFISCAL           QTDIASLEMBRETE    NUMBER(3,0)               Lembrar apartir de quantos dias            OPERACIONAL                        —
PCOBRIGACAOFISCAL              QTDIASAVISO    NUMBER(3,0) Enviar avisos com o intervalo de quantos dias            OPERACIONAL                        —
PCOBRIGACAOFISCAL CONTINUALEMBRETEAPOSVENC    VARCHAR2(1)                     Lembrar após o vencimento            OPERACIONAL                        —
PCOBRIGACAOFISCAL          DESCARTARAGENDA    VARCHAR2(1)                              Descartar agenda            OPERACIONAL                        —
PCOBRIGACAOFISCAL             OBSOBRFISCAL VARCHAR2(4000)                                           Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*