# 📊 Tabela: PCCONSMARGEMGARANTIDA

### Estrutura de Colunas e Restrições

               Tabela                  Coluna  Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONSMARGEMGARANTIDA                     MES   VARCHAR2(2)              Mês da consolidação    CHAVE PRIMÁRIA (PK)                        —
PCCONSMARGEMGARANTIDA                     ANO   VARCHAR2(4)              Ano da consolidação    CHAVE PRIMÁRIA (PK)                        —
PCCONSMARGEMGARANTIDA               CODFILIAL   VARCHAR2(2)                 Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCCONSMARGEMGARANTIDA               CODFORNEC   NUMBER(6,0)             Código do fornecedor    CHAVE PRIMÁRIA (PK)                        —
PCCONSMARGEMGARANTIDA                VLRVERBA  NUMBER(18,6)                  Valor em verbas            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA              VLRDESPESA  NUMBER(18,6)               Valor das despesas            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA                VLRCUSTO  NUMBER(18,6)                   Valor do custo            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA          VLRFATURAMENTO  NUMBER(18,6)                Valor faturamento            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA    VLRDESCONTOCOMERCIAL  NUMBER(18,6)         Valor desconto comercial            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA          VLRLIVREDEBITO  NUMBER(18,6)            Valor livre de débito            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA              VLRLIQUIDO  NUMBER(18,6)                    Valor líquido            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA             VLRDESCONTO  NUMBER(18,6)                Valor do desconto            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA              PERCMARGEM  NUMBER(18,6)             Percentual de margem            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA         PERCMARGEMVERBA  NUMBER(18,6)          Percentual margem verba            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA    PERCMARGEMCOMDESPESA  NUMBER(18,6) Percentual da margem com despesa            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA VLRACERTOMARGEMACORDADA  NUMBER(18,6)     Valor acerto margem acordada            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA     PERCMARGEMGARANTIDA  NUMBER(18,6)   Percentual da margem garantida            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA            DATAAPURACAO          DATE     Data de apuração do registro            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA              CODUSUARIO   NUMBER(6,0)                Código do usuário            OPERACIONAL                        —
PCCONSMARGEMGARANTIDA                 USUARIO VARCHAR2(100)                  Nome do usuário            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*