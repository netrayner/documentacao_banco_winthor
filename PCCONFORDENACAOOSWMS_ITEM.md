# 📊 Tabela: PCCONFORDENACAOOSWMS_ITEM

### Estrutura de Colunas e Restrições

                   Tabela            Coluna Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFORDENACAOOSWMS_ITEM CODORDENACAOITENS  NUMBER(4,0)  Código da ordenação dos ítens    CHAVE PRIMÁRIA (PK)                        —
PCCONFORDENACAOOSWMS_ITEM      CODORDENACAO  NUMBER(4,0)            Código da ordenação CHAVE ESTRANGEIRA (FK)       PCCONFORDENACAOOSWMS
PCCONFORDENACAOOSWMS_ITEM    TIPO_ORDENACAO  VARCHAR2(2) Tipo da ordenação - o.s./ítens            OPERACIONAL                        —
PCCONFORDENACAOOSWMS_ITEM             ORDEM  NUMBER(5,0)          Sequencia dos valores            OPERACIONAL                        —
PCCONFORDENACAOOSWMS_ITEM             VALOR  NUMBER(5,0)                  Valor do ítem            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*