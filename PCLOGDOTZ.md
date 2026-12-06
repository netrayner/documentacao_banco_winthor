# 📊 Tabela: PCLOGDOTZ

### Estrutura de Colunas e Restrições

   Tabela             Coluna Tipo/Tamanho     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGDOTZ           DTINICIO         DATE             Data inicio            OPERACIONAL                        —
PCLOGDOTZ            DTFINAL         DATE              Data Final            OPERACIONAL                        —
PCLOGDOTZ          CODFILIAL  VARCHAR2(2)        Código da filial            OPERACIONAL                        —
PCLOGDOTZ        CODLOJADOTZ VARCHAR2(20)     Código da loja dotz            OPERACIONAL                        —
PCLOGDOTZ    CODPROMOCAODOTZ  VARCHAR2(5) Código da promoção dotz            OPERACIONAL                        —
PCLOGDOTZ    CODPARCEIRODOTZ  VARCHAR2(9) Código do parceiro dotz            OPERACIONAL                        —
PCLOGDOTZ FATORCONVERSAODOTZ  NUMBER(5,0)      Fator de conversão            OPERACIONAL                        —
PCLOGDOTZ    NOMEEMPRESADOTZ VARCHAR2(50)    Nome da empresa dotz            OPERACIONAL                        —
PCLOGDOTZ     VALORPONTODOTZ  NUMBER(5,4)          Valor do ponto            OPERACIONAL                        —
PCLOGDOTZ            CODDOTZ  NUMBER(6,0)                  Código            OPERACIONAL                        —
PCLOGDOTZ         DTEXCLUSAO         DATE        Data da exclusão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*