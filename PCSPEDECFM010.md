# 📊 Tabela: PCSPEDECFM010

### Estrutura de Colunas e Restrições

       Tabela                 Coluna  Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSPEDECFM010                     ID   NUMBER(8,0)            Identificador único do registro (PK)    CHAVE PRIMÁRIA (PK)                        —
PCSPEDECFM010              CODFILIAL   VARCHAR2(2)                    Cód da filial  do lançamento            OPERACIONAL                        —
PCSPEDECFM010              EXERCICIO   NUMBER(4,0)                               Ano do lançamento            OPERACIONAL                        —
PCSPEDECFM010               CODCONTA  VARCHAR2(30)              Código da conta do plano de contas            OPERACIONAL                        —
PCSPEDECFM010              DESCRICAO VARCHAR2(400)                         Descrição do lançamento            OPERACIONAL                        —
PCSPEDECFM010              DTCRIACAO          DATE                     Data de criação do registro            OPERACIONAL                        —
PCSPEDECFM010         CODCONTAPLANOA   VARCHAR2(7)         Código do lançamento de origem da conta            OPERACIONAL                        —
PCSPEDECFM010       DTLIMITEUSODALDO          DATE          Data limite para uso do saldo da conta            OPERACIONAL                        —
PCSPEDECFM010            TIPOTRIBUTO       CHAR(1)              I=Imposto de Renda Pessoa Jurídica            OPERACIONAL                        —
PCSPEDECFM010           SALDOINICIAL  NUMBER(22,4)                                   Saldo inicial            OPERACIONAL                        —
PCSPEDECFM010                  SINAL       CHAR(1)                       D = débito ou C = Crédito            OPERACIONAL                        —
PCSPEDECFM010                   CNPJ  VARCHAR2(18)                         CNPJ da empresa credora            OPERACIONAL                        —
PCSPEDECFM010                  LALUR       CHAR(1)                           S = LALUR ou N = LACS            OPERACIONAL                        —
PCSPEDECFM010         CODCONTAPLANOB  VARCHAR2(10)             Código do plano de conta ECF tipo B            OPERACIONAL                        —
PCSPEDECFM010      DTLIMITEUSODALDOB          DATE Data limite de uso da conta do plano de conta B            OPERACIONAL                        —
PCSPEDECFM010           TIPOTRIBUTOB   VARCHAR2(1)    Tipo de tributo da conta do plano de conta B            OPERACIONAL                        —
PCSPEDECFM010 DESCRICAO_CONTA_PLANOB VARCHAR2(500)   Descrição da conta do plano de conta B do ECF            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*