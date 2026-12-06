# 📊 Tabela: PCCOTACAOCIAP

### Estrutura de Colunas e Restrições

       Tabela            Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOTACAOCIAP        NUMCOTACAO  NUMBER(8,0)                       Número da Cotação    CHAVE PRIMÁRIA (PK)                        —
PCCOTACAOCIAP     DTINIVIGENCIA         DATE                             Data Inicio            OPERACIONAL                        —
PCCOTACAOCIAP     DTFIMVIGENCIA         DATE                                Data Fim            OPERACIONAL                        —
PCCOTACAOCIAP        DTCADASTRO         DATE                         Data da Cotação            OPERACIONAL                        —
PCCOTACAOCIAP       CODFUNCLANC  NUMBER(8,0)           Código do usuário de inclusão            OPERACIONAL                        —
PCCOTACAOCIAP         CODROTINA  NUMBER(8,0)                        Código da rotina            OPERACIONAL                        —
PCCOTACAOCIAP            NUMPED NUMBER(10,0)    Número do pedido de compra vinculado            OPERACIONAL                        —
PCCOTACAOCIAP UTLPRAZOMEDFORNEC  VARCHAR2(1)          Utiliza prazo médio Fornecedor            OPERACIONAL                        —
PCCOTACAOCIAP        CODPARCELA  NUMBER(6,0) Código Parcela geração C.Pagar Previsto            OPERACIONAL                        —
PCCOTACAOCIAP      TIPODESCARGA  VARCHAR2(1)         Tipo descarga geração do pedido            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*