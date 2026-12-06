# 📊 Tabela: PCCOMISSAOATIVI

### Estrutura de Colunas e Restrições

         Tabela      Coluna Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMISSAOATIVI    CODFAIXA  NUMBER(8,0)    Código da Faixa de Comissionamento    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSAOATIVI        TIPO  VARCHAR2(3) Indica o tipo da comissão por Cliente            OPERACIONAL                        —
PCCOMISSAOATIVI PERCDESCINI NUMBER(18,6)             Faixa de Desconto Inicial            OPERACIONAL                        —
PCCOMISSAOATIVI PERCDESCFIM NUMBER(18,6)               Faixa de Desconto Final            OPERACIONAL                        —
PCCOMISSAOATIVI      PERCOM  NUMBER(8,4)                Percentual de Comissão            OPERACIONAL                        —
PCCOMISSAOATIVI     CODATIV  NUMBER(6,0)                   Código da Atividade            OPERACIONAL                        —
PCCOMISSAOATIVI   CODFORNEC  NUMBER(6,0)                  Código do Fornecedor            OPERACIONAL                        —
PCCOMISSAOATIVI    CODGRUPO  NUMBER(6,0)                       Código do Grupo            OPERACIONAL                        —
PCCOMISSAOATIVI     CODPROD  NUMBER(6,0)                     Código do Produto            OPERACIONAL                        —
PCCOMISSAOATIVI        DATA         DATE                      Data da Inclusão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*