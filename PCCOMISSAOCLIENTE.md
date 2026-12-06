# 📊 Tabela: PCCOMISSAOCLIENTE

### Estrutura de Colunas e Restrições

           Tabela      Coluna Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMISSAOCLIENTE    CODFAIXA  NUMBER(8,0)    Código da Faixa de Comissionamento    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSAOCLIENTE        TIPO  VARCHAR2(3) Indica o tipo da comissão por Cliente            OPERACIONAL                        —
PCCOMISSAOCLIENTE PERCDESCINI NUMBER(18,6)             Faixa de Desconto Inicial            OPERACIONAL                        —
PCCOMISSAOCLIENTE PERCDESCFIM NUMBER(18,6)               Faixa de Desconto Final            OPERACIONAL                        —
PCCOMISSAOCLIENTE      PERCOM  NUMBER(8,4)                Percentual de Comissão            OPERACIONAL                        —
PCCOMISSAOCLIENTE      CODCLI  NUMBER(6,0)                     Código do Cliente            OPERACIONAL                        —
PCCOMISSAOCLIENTE   CODFORNEC  NUMBER(6,0)                  Código do Fornecedor            OPERACIONAL                        —
PCCOMISSAOCLIENTE    CODGRUPO  NUMBER(6,0)                       Código do Grupo            OPERACIONAL                        —
PCCOMISSAOCLIENTE     CODPROD  NUMBER(6,0)                     Código do Produto            OPERACIONAL                        —
PCCOMISSAOCLIENTE        DATA         DATE                      Data da Inclusão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*