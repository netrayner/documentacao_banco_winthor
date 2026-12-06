# 📊 Tabela: PCCOMPOSICAOPRODBENEFIC

### Estrutura de Colunas e Restrições

                 Tabela          Coluna Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMPOSICAOPRODBENEFIC       CODFILIAL  VARCHAR2(2)                Código da Filial    CHAVE PRIMÁRIA (PK)                        —
PCCOMPOSICAOPRODBENEFIC         CODPROD  NUMBER(6,0)   Código do Produto beneficiado    CHAVE PRIMÁRIA (PK)                        —
PCCOMPOSICAOPRODBENEFIC       CODINSUMO  NUMBER(6,0)                Código do Insumo    CHAVE PRIMÁRIA (PK)                        —
PCCOMPOSICAOPRODBENEFIC              QT NUMBER(14,8)                      Quantidade            OPERACIONAL                        —
PCCOMPOSICAOPRODBENEFIC           PUNIT NUMBER(18,6)        Valor unitário do insumo            OPERACIONAL                        —
PCCOMPOSICAOPRODBENEFIC     NUMTRANSENT NUMBER(10,0) Número da transação de entrada.    CHAVE PRIMÁRIA (PK)                        —
PCCOMPOSICAOPRODBENEFIC      DTCADASTRO         DATE                   Data cadastro            OPERACIONAL                        —
PCCOMPOSICAOPRODBENEFIC CODFUNCCADASTRO  NUMBER(8,0)                  Código usuário            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*