# 📊 Tabela: PCDOTZC

### Estrutura de Colunas e Restrições

 Tabela             Coluna Tipo/Tamanho     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOTZC           DTINICIO         DATE             Data inicio            OPERACIONAL                        —
PCDOTZC            DTFINAL         DATE              Data Final            OPERACIONAL                        —
PCDOTZC          CODFILIAL  VARCHAR2(2)        Código da filial            OPERACIONAL                        —
PCDOTZC        CODLOJADOTZ VARCHAR2(20)     Código da loja dotz            OPERACIONAL                        —
PCDOTZC    CODPROMOCAODOTZ  VARCHAR2(5) Código da promoção dotz            OPERACIONAL                        —
PCDOTZC    CODPARCEIRODOTZ  VARCHAR2(9) Código do parceiro dotz            OPERACIONAL                        —
PCDOTZC FATORCONVERSAODOTZ  NUMBER(5,0)      Fator de conversão            OPERACIONAL                        —
PCDOTZC    NOMEEMPRESADOTZ VARCHAR2(50)    Nome da empresa dotz            OPERACIONAL                        —
PCDOTZC     VALORPONTODOTZ  NUMBER(5,4)          Valor do ponto            OPERACIONAL                        —
PCDOTZC            CODDOTZ  NUMBER(6,0)                  Código            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*