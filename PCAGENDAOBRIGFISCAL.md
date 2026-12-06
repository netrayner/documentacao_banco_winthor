# 📊 Tabela: PCAGENDAOBRIGFISCAL

### Estrutura de Colunas e Restrições

             Tabela                   Coluna Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAGENDAOBRIGFISCAL                CODAGENDA  NUMBER(6,0)                           Codigo da Agenda    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAOBRIGFISCAL               DESCAGENDA VARCHAR2(40)                        Descricao da Agenda            OPERACIONAL                        —
PCAGENDAOBRIGFISCAL             CODOBRFISCAL  NUMBER(6,0)                 Codigo da Obrigação Fiscal            OPERACIONAL                        —
PCAGENDAOBRIGFISCAL         CONSIDERADIAUTIL  VARCHAR2(1)              Considerar somente dias uteis            OPERACIONAL                        —
PCAGENDAOBRIGFISCAL      CONSIDERASABADOUTIL  VARCHAR2(1)                  Considera sabado dia util            OPERACIONAL                        —
PCAGENDAOBRIGFISCAL           QTDIASLEMBRETE  NUMBER(3,0)          Enviar recados apartir de que dia            OPERACIONAL                        —
PCAGENDAOBRIGFISCAL              QTDIASAVISO  NUMBER(2,0)   Enviar recado de quantos em quantos dias            OPERACIONAL                        —
PCAGENDAOBRIGFISCAL CONTINUALEMBRETEAPOSVENC  VARCHAR2(1)                  Lembrar após o vencimento            OPERACIONAL                        —
PCAGENDAOBRIGFISCAL          DESCARTARAGENDA  VARCHAR2(1)                           Descartar agenda            OPERACIONAL                        —
PCAGENDAOBRIGFISCAL            MATRICULALANC  NUMBER(8,0) Matricula do funcionário que lançou agenda            OPERACIONAL                        —
PCAGENDAOBRIGFISCAL                 DATALANC         DATE             Data de lançamento do registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*