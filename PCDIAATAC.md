# 📊 Tabela: PCDIAATAC

### Estrutura de Colunas e Restrições

   Tabela          Coluna Tipo/Tamanho     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDIAATAC          CODIGO  NUMBER(8,0)  Sequencial do registro    CHAVE PRIMÁRIA (PK)                        —
PCDIAATAC       CODFILIAL  VARCHAR2(2)        Código da filial            OPERACIONAL                        —
PCDIAATAC         DIAATAC         DATE          Dia do atacado            OPERACIONAL                        —
PCDIAATAC     NOMEDIAATAC VARCHAR2(40)   Descrição da promoção            OPERACIONAL                        —
PCDIAATAC     CODFUNCLANC  NUMBER(8,0)   Usuário do lançamento            OPERACIONAL                        —
PCDIAATAC          DTLANC         DATE      Data de lançamento            OPERACIONAL                        —
PCDIAATAC        DTCANCEL         DATE    Data de cancelamento            OPERACIONAL                        —
PCDIAATAC   CODFUNCCANCEL  NUMBER(8,0) Usuário do cancelamento            OPERACIONAL                        —
PCDIAATAC    MOTIVOCANCEL VARCHAR2(80)  Motivo do cancelamento            OPERACIONAL                        —
PCDIAATAC        CODDEPTO  NUMBER(6,0)  Código do Departamento            OPERACIONAL                        —
PCDIAATAC          CODSEC  NUMBER(6,0)         Código da Seção            OPERACIONAL                        —
PCDIAATAC    CODCATEGORIA  NUMBER(6,0)     Código da categoria            OPERACIONAL                        —
PCDIAATAC CODSUBCATEGORIA  NUMBER(6,0)  Código da Subcategoria            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*