# 📊 Tabela: PCLAYOUTCOB

### Estrutura de Colunas e Restrições

     Tabela                  Coluna  Tipo/Tamanho                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLAYOUTCOB                  CODIGO        NUMBER                                   Código layout de cobrança magnética    CHAVE PRIMÁRIA (PK)                        —
PCLAYOUTCOB               DESCRICAO VARCHAR2(100)                                Descrição layout de cobrança magnética            OPERACIONAL                        —
PCLAYOUTCOB                 REMESSA   VARCHAR2(1)                                                            É remessa?            OPERACIONAL                        —
PCLAYOUTCOB                PROCESSO        NUMBER                                                             Processo?            OPERACIONAL                        —
PCLAYOUTCOB                TAMLINHA        NUMBER                                                      Tamanho da linha            OPERACIONAL                        —
PCLAYOUTCOB             POSSUIERROS   VARCHAR2(1)                                                         Possui erros?            OPERACIONAL                        —
PCLAYOUTCOB POSSUIHEADERTRAILERLOTE   VARCHAR2(1)                                        Possui header, trailer e lote?            OPERACIONAL                        —
PCLAYOUTCOB         FORMATACAOTEXTO        NUMBER                     Formatação dos textos usada na geração do arquivo            OPERACIONAL                        —
PCLAYOUTCOB       FORMATACAOINTEIRO        NUMBER Formatação dos números sem casas decimais usada na geração do arquivo            OPERACIONAL                        —
PCLAYOUTCOB         FORMATACAOFLOAT        NUMBER       Formatação dos números com decimais usada na geração do arquivo            OPERACIONAL                        —
PCLAYOUTCOB          FORMATACAODATA        NUMBER                      Formatação das datas usada na geração do arquivo            OPERACIONAL                        —
PCLAYOUTCOB        GERARLINHABRANCO   VARCHAR2(1)                   Gerar última linha do arquivo de Remessa em branco.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*