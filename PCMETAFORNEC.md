# 📊 Tabela: PCMETAFORNEC

### Estrutura de Colunas e Restrições

      Tabela       Coluna Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMETAFORNEC    CODFILIAL  VARCHAR2(2)                Indica o código da filial.    CHAVE PRIMÁRIA (PK)                        —
PCMETAFORNEC    CODFORNEC  NUMBER(6,0)            Indica o código do fornecedor.    CHAVE PRIMÁRIA (PK)                        —
PCMETAFORNEC         DATA         DATE        Indica a data de inclisão da meta.    CHAVE PRIMÁRIA (PK)                        —
PCMETAFORNEC PERVENDAPREV  NUMBER(5,2) Indica a previsão do percentual de venda.            OPERACIONAL                        —
PCMETAFORNEC  VLVENDAPREV NUMBER(14,2)      Indica a previsão do valor de venda.            OPERACIONAL                        —
PCMETAFORNEC      VLVENDA NUMBER(14,2)                Indica a previsão de venda            OPERACIONAL                        —
PCMETAFORNEC  VLCUSTOREAL NUMBER(14,2)             Indica o valor do custo real.            OPERACIONAL                        —
PCMETAFORNEC   VLCUSTOFIN NUMBER(14,2)       Indica o valor do custo financeiro.            OPERACIONAL                        —
PCMETAFORNEC     VLTABELA NUMBER(14,2)                 Indica o valor de tabela.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*