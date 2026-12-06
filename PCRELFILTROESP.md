# 📊 Tabela: PCRELFILTROESP

### Estrutura de Colunas e Restrições

        Tabela         Coluna  Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRELFILTROESP   CODRELATORIO   NUMBER(4,0)                            CÓDIGO DO RELATORIO            OPERACIONAL                        —
PCRELFILTROESP      CODFILTRO   NUMBER(6,0)                               CÓDIGO DO FILTRO    CHAVE PRIMÁRIA (PK)                        —
PCRELFILTROESP      NOMECAMPO VARCHAR2(100)                        NOME DO CAMPO DA TABELA            OPERACIONAL                        —
PCRELFILTROESP       OPERADOR  VARCHAR2(20)                     OPERADOR DA CLAUSULA WHERE            OPERACIONAL                        —
PCRELFILTROESP          VALOR VARCHAR2(100) VALOR DO FILTRO REFERENTE AO CAMPO SELECIONADO            OPERACIONAL                        —
PCRELFILTROESP OPERADORLOGICO   VARCHAR2(3)                      OPERADOR LOGICO (AND, OR)            OPERACIONAL                        —
PCRELFILTROESP          ORDEM   NUMBER(4,0)                               ORDEM DO FILTRO             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*