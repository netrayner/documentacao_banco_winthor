# 📊 Tabela: PCKPI

### Estrutura de Colunas e Restrições

Tabela            Coluna  Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
 PCKPI         CODIGOKPI  NUMBER(20,0)                 Código do KPI    CHAVE PRIMÁRIA (PK)                        —
 PCKPI              NOME  VARCHAR2(30)                   Nome do KPI            OPERACIONAL                        —
 PCKPI         DESCRICAO VARCHAR2(255)           Detalhamento do KPI            OPERACIONAL                        —
 PCKPI               TAG  VARCHAR2(15)       Label Decorativa do KPI            OPERACIONAL                        —
 PCKPI              TIPO  VARCHAR2(15)                   Tipo do KPI            OPERACIONAL                        —
 PCKPI           TAMANHO  VARCHAR2(15)                Tamanho do KPI            OPERACIONAL                        —
 PCKPI        ARQUIVOSQL          CLOB        Select a ser executado            OPERACIONAL                        —
 PCKPI       VALORMAXIMO  NUMBER(16,2)        Valor máximo da escala            OPERACIONAL                        —
 PCKPI       VALORMINIMO  NUMBER(16,2)        Valor minimo da escala            OPERACIONAL                        —
 PCKPI       AREANEGOCIO  VARCHAR2(25)               Area de negocio            OPERACIONAL                        —
 PCKPI           PREFIXO   VARCHAR2(2)              Prefixo númerico            OPERACIONAL                        —
 PCKPI            SUFIXO   VARCHAR2(2)               Sufixo numerico            OPERACIONAL                        —
 PCKPI    INVERTERESCALA       CHAR(1)               Inverter escala            OPERACIONAL                        —
 PCKPI            ESTADO  VARCHAR2(60) Estado da ultima consolidação            OPERACIONAL                        —
 PCKPI QTDECASASDECIMAIS   NUMBER(1,0)  Quantidade de casas decimais            OPERACIONAL                        —
 PCKPI          EDITAVEL       CHAR(1)         Permissão para editar            OPERACIONAL                        —
 PCKPI       AGENDAMENTO          CLOB  Agendamento consolidação KPI            OPERACIONAL                        —
 PCKPI             ATIVO       CHAR(1)          KPI Ativo ou Inativo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*