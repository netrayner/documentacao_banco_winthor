# 📊 Tabela: PCCOMISSAOFORNEC

### Estrutura de Colunas e Restrições

          Tabela      Coluna Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMISSAOFORNEC    CODFAIXA  NUMBER(8,0)    Código da Faixa de Comissionamento    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSAOFORNEC        TIPO  VARCHAR2(3) Indica o tipo da comissão por Cliente            OPERACIONAL                        —
PCCOMISSAOFORNEC PERCDESCINI NUMBER(18,6)             Faixa de Desconto Inicial            OPERACIONAL                        —
PCCOMISSAOFORNEC PERCDESCFIM NUMBER(18,6)               Faixa de Desconto Final            OPERACIONAL                        —
PCCOMISSAOFORNEC      PERCOM  NUMBER(8,4)                Percentual de Comissão            OPERACIONAL                        —
PCCOMISSAOFORNEC   CODFORNEC  NUMBER(6,0)                  Código do Fornecedor            OPERACIONAL                        —
PCCOMISSAOFORNEC    CODGRUPO  NUMBER(6,0)                       Código do Grupo            OPERACIONAL                        —
PCCOMISSAOFORNEC     CODPROD  NUMBER(6,0)                     Código do Produto            OPERACIONAL                        —
PCCOMISSAOFORNEC        DATA         DATE                      Data da Inclusão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*