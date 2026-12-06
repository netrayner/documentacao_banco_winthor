# 📊 Tabela: PCPROFISSIONAL

### Estrutura de Colunas e Restrições

        Tabela              Coluna  Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPROFISSIONAL     CODPROFISSIONAL   NUMBER(6,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPROFISSIONAL           DESCRICAO  VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL          PERCOMPROF   NUMBER(6,2)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL         TIPOSORTEIO   VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL           CODBRINDE   NUMBER(4,0)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL UTILIZACOMISSAOPROD   VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL            TIPOPROF  VARCHAR2(50)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL          DTCADASTRO          DATE                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL          CODFUNCCAD   NUMBER(8,0)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL          DTULTALTER          DATE                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL     CODFUNCULTALTER   NUMBER(8,0)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL                CNPJ  VARCHAR2(18)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL               RG_IE  VARCHAR2(15)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL            ENDERECO  VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL              BAIRRO  VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL                 CEP   VARCHAR2(9)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL                FONE  VARCHAR2(13)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL               EMAIL VARCHAR2(100)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL              CIDADE  VARCHAR2(15)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL             CELULAR  VARCHAR2(18)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL              DTNASC          DATE                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL                  UF   VARCHAR2(2)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL               BANCO   NUMBER(4,0)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL             AGENCIA   VARCHAR2(6)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL               CONTA  VARCHAR2(10)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL               ANUAL   VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL            PALESTRA   VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL         DTULTACERTO          DATE                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL           PROFISSAO VARCHAR2(100)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL           ATIVIDADE  VARCHAR2(18)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL            SITUACAO  VARCHAR2(15)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL          DTEXCLUSAO  VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL     CODFUNCEXCLUSAO  VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCPROFISSIONAL             CODUSUR   NUMBER(4,0)  CODIGO DE VENDEDOR            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*