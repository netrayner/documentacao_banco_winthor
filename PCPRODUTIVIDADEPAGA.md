# 📊 Tabela: PCPRODUTIVIDADEPAGA

### Estrutura de Colunas e Restrições

             Tabela               Coluna Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUTIVIDADEPAGA CODPRODUTIVIDADEPAGA  NUMBER(6,0)                         Cód. Da produtividade paga.    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTIVIDADEPAGA                  MES  VARCHAR2(2)                 Referencia do mês de produtividade.            OPERACIONAL                        —
PCPRODUTIVIDADEPAGA                  ANO  VARCHAR2(4)                 Referencia do ano de produtividade.            OPERACIONAL                        —
PCPRODUTIVIDADEPAGA    TIPOPRODUTIVIDADE  VARCHAR2(1)                Referencia do itpo de produtividade.            OPERACIONAL                        —
PCPRODUTIVIDADEPAGA           CODFUNCSEP  NUMBER(8,0)                                 Cód. Do fornecedor.            OPERACIONAL                        —
PCPRODUTIVIDADEPAGA          METAINICIAL NUMBER(20,6)                Valor minimo da meta a ser cumprida.            OPERACIONAL                        —
PCPRODUTIVIDADEPAGA            METAFINAL NUMBER(20,6) O maior valor da meta que se espera a ser cumprida.            OPERACIONAL                        —
PCPRODUTIVIDADEPAGA           METAAPAGAR NUMBER(20,6)                     Valor a pagar da meta cumprida.            OPERACIONAL                        —
PCPRODUTIVIDADEPAGA        METAREALIZADA NUMBER(20,6)                      Meta realizada pelo separador.            OPERACIONAL                        —
PCPRODUTIVIDADEPAGA           VLORIGINAL NUMBER(20,6)                  Valor a ser pago para o separador.            OPERACIONAL                        —
PCPRODUTIVIDADEPAGA             VLAPAGAR NUMBER(20,6)             Valor real a ser paga para o separador.            OPERACIONAL                        —
PCPRODUTIVIDADEPAGA               RECNUM  NUMBER(8,0) Numero que faz referencia ao contas a pagar gerado.            OPERACIONAL                        —
PCPRODUTIVIDADEPAGA         CODMETAVALOR  NUMBER(6,0)                 Código relacionado à meta escolhida            OPERACIONAL                        —
PCPRODUTIVIDADEPAGA            CODFILIAL  VARCHAR2(2)                                    Código da filial            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*