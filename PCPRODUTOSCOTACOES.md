# 📊 Tabela: PCPRODUTOSCOTACOES

### Estrutura de Colunas e Restrições

            Tabela                Coluna Tipo/Tamanho    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUTOSCOTACOES             CODEDITAL  NUMBER(9,0)          Códigoedital.    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOSCOTACOES               CODPROD  NUMBER(9,0)         CódigoProduto.            OPERACIONAL                        —
PCPRODUTOSCOTACOES                  LOTE VARCHAR2(10)                  Lote.    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOSCOTACOES           NUMERO_ITEM  NUMBER(9,0)          Numerodoitem.    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOSCOTACOES PERCENTUALBONIFICACAO NUMBER(18,6) Percentualbonificação.            OPERACIONAL                        —
PCPRODUTOSCOTACOES   PERCENTUALCOMERCIAL NUMBER(18,6)   Percentualcomercial.            OPERACIONAL                        —
PCPRODUTOSCOTACOES     PERCENTUALREPASSE NUMBER(18,6)     Percentualrepasse.            OPERACIONAL                        —
PCPRODUTOSCOTACOES            PRECOBRUTO NUMBER(18,6)            Preçobruto.            OPERACIONAL                        —
PCPRODUTOSCOTACOES   MIXPRECO_VENDA_INIC NUMBER(18,6)  Mixpreçovendainicial.            OPERACIONAL                        —
PCPRODUTOSCOTACOES    MIXPRECO_VENDA_MIN NUMBER(18,6)   Mixpreçovendaminimo.            OPERACIONAL                        —
PCPRODUTOSCOTACOES     MIXPERCENTUAL_IMP NUMBER(18,6) Mexpercentualimpostos.            OPERACIONAL                        —
PCPRODUTOSCOTACOES         PERCENTUALCAP NUMBER(18,6)         PercentualCAP.            OPERACIONAL                        —
PCPRODUTOSCOTACOES        PERCENTUALICMS NUMBER(18,6)        PercentualICMS.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*