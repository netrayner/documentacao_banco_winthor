# 📊 Tabela: PCREINFR4010C

### Estrutura de Colunas e Restrições

       Tabela       Coluna  Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREINFR4010C           ID   NUMBER(8,0)                     Identificador            OPERACIONAL                        —
PCREINFR4010C      GRUPOID   NUMBER(8,0)            Identificador do grupo            OPERACIONAL                        —
PCREINFR4010C          MES   NUMBER(8,0)                 Mês de referência            OPERACIONAL                        —
PCREINFR4010C          ANO   NUMBER(8,0)                 Ano de referência            OPERACIONAL                        —
PCREINFR4010C    CODFORNEC   NUMBER(8,0)              Código do fornecedor            OPERACIONAL                        —
PCREINFR4010C TIPOPARCEIRO   VARCHAR2(1)                  Tipo do parceiro            OPERACIONAL                        —
PCREINFR4010C    CODFILIAL   VARCHAR2(2)                  Código da filial            OPERACIONAL                        —
PCREINFR4010C       RECIBO VARCHAR2(150) Número de identificação do recibo            OPERACIONAL                        —
PCREINFR4010C  DTALTERACAO          DATE                 Data da alteração            OPERACIONAL                        —
PCREINFR4010C       ID_XML VARCHAR2(100)                Id do XML de envio            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*