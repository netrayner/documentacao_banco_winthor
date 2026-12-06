# 📊 Tabela: PCLAYOUTBAIXACRED

### Estrutura de Colunas e Restrições

           Tabela          Coluna  Tipo/Tamanho                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLAYOUTBAIXACRED          CODIGO   NUMBER(8,0)                                                                               Código do layout    CHAVE PRIMÁRIA (PK)                        —
PCLAYOUTBAIXACRED       DESCRICAO VARCHAR2(150)                                                                            Descrição do layout            OPERACIONAL                        —
PCLAYOUTBAIXACRED          VERSAO  VARCHAR2(25)                                                                              Versão do arquivo            OPERACIONAL                        —
PCLAYOUTBAIXACRED        TIPODADO   VARCHAR2(1)                                                              Define o tipo de dados CSV ou TXT            OPERACIONAL                        —
PCLAYOUTBAIXACRED     DELIMITADOR   VARCHAR2(1)                                                                           Caracter delimitador            OPERACIONAL                        —
PCLAYOUTBAIXACRED          MARGEM   NUMBER(4,2)                            Campo indica o valor aceito na diferença durante a baixa automatica            OPERACIONAL                        —
PCLAYOUTBAIXACRED   LAYOUTPROPRIO   VARCHAR2(1)                                                                   Indica se o layout é próprio            OPERACIONAL                        —
PCLAYOUTBAIXACRED     USANUMCUPOM   VARCHAR2(1)                                                                          Usa o número do cupom            OPERACIONAL                        —
PCLAYOUTBAIXACRED USACODLOJASITEF   VARCHAR2(1)                             Usa o CodLojaSitef cadastrado para identificar a filial do Título.            OPERACIONAL                        —
PCLAYOUTBAIXACRED      MARGEMDATA   NUMBER(2,0) Valor de dias de margem para vinculo entre registro de arquivo de retorno e título do sistema.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*