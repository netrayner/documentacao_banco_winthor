# 📊 Tabela: PCREINFR4040C

### Estrutura de Colunas e Restrições

       Tabela      Coluna  Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREINFR4040C          ID   NUMBER(8,0)                     Identificador            OPERACIONAL                        —
PCREINFR4040C     GRUPOID   NUMBER(8,0)            Identificador do grupo            OPERACIONAL                        —
PCREINFR4040C         MES   NUMBER(8,0)                 Mês de referência            OPERACIONAL                        —
PCREINFR4040C         ANO   NUMBER(8,0)                 Ano de referência            OPERACIONAL                        —
PCREINFR4040C   CODFILIAL   VARCHAR2(2)                  Código da filial            OPERACIONAL                        —
PCREINFR4040C      RECIBO VARCHAR2(150) Número de identificação do recibo            OPERACIONAL                        —
PCREINFR4040C DTALTERACAO          DATE                 Data da alteração            OPERACIONAL                        —
PCREINFR4040C      ID_XML VARCHAR2(100)                Id do XML de envio            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*