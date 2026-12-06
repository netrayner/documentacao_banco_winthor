# 📊 Tabela: PCCONSMGCONTACOR

### Estrutura de Colunas e Restrições

          Tabela          Coluna  Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONSMGCONTACOR              ID   NUMBER(6,0)                   Chave da tabela    CHAVE PRIMÁRIA (PK)                        —
PCCONSMGCONTACOR        IDORIGEM  VARCHAR2(20)         Chave da tabela de origem            OPERACIONAL                        —
PCCONSMGCONTACOR       CODFORNEC   NUMBER(6,0)              Código do fornecedor            OPERACIONAL                        —
PCCONSMGCONTACOR       CODFILIAL   VARCHAR2(2)                  Código da filial            OPERACIONAL                        —
PCCONSMGCONTACOR        CODCONTA  NUMBER(10,0)                   Código da conta            OPERACIONAL                        —
PCCONSMGCONTACOR          DTLANC          DATE                Data de lançamento            OPERACIONAL                        —
PCCONSMGCONTACOR       HISTORICO VARCHAR2(200)                         Histórico            OPERACIONAL                        —
PCCONSMGCONTACOR             ANO   VARCHAR2(4)                 Ano de lançamento            OPERACIONAL                        —
PCCONSMGCONTACOR             MES   VARCHAR2(2)                 Mês de lançamento            OPERACIONAL                        —
PCCONSMGCONTACOR    TOTALDEBCRED  NUMBER(18,6)       Total de débitos e créditos            OPERACIONAL                        —
PCCONSMGCONTACOR  VALORANOANTDEB  NUMBER(18,6)  Valor de débitos do ano anterior            OPERACIONAL                        —
PCCONSMGCONTACOR VALORANOANTCRED  NUMBER(18,6) Valor de créditos do ano anterior            OPERACIONAL                        —
PCCONSMGCONTACOR     VALORPCLANC  NUMBER(18,6)        Valor total de lançamentos            OPERACIONAL                        —
PCCONSMGCONTACOR VALORPCMOVCRFOR  NUMBER(18,6)             Valor total de verbas            OPERACIONAL                        —
PCCONSMGCONTACOR     SALDOANOANT  NUMBER(18,6)                Saldo ano anterior            OPERACIONAL                        —
PCCONSMGCONTACOR    DATAAPURACAO          DATE                  Data de apuração            OPERACIONAL                        —
PCCONSMGCONTACOR      CODUSUARIO   NUMBER(6,0)                 Código do usuário            OPERACIONAL                        —
PCCONSMGCONTACOR         USUARIO VARCHAR2(100)                   Nome do usuário            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*