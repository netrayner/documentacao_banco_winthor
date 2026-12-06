# 📊 Tabela: PCNFBASEPREENT

### Estrutura de Colunas e Restrições

        Tabela                Coluna Tipo/Tamanho                                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFBASEPREENT              ALIQUOTA  NUMBER(5,2)                                                                                 Sem descrição            OPERACIONAL                        —
PCNFBASEPREENT                VLBASE NUMBER(12,2)                                                                                 Sem descrição            OPERACIONAL                        —
PCNFBASEPREENT         NUMTRANSVENDA NUMBER(10,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCNFBASEPREENT                VLICMS NUMBER(12,2)                                                                                 Sem descrição            OPERACIONAL                        —
PCNFBASEPREENT           NUMTRANSENT NUMBER(10,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCNFBASEPREENT               CODCONT NUMBER(10,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCNFBASEPREENT             CODFISCAL  NUMBER(8,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCNFBASEPREENT              VLBASENF NUMBER(12,2)                                                                                 Sem descrição            OPERACIONAL                        —
PCNFBASEPREENT                  TIPO  VARCHAR2(1)                                                                                 Sem descrição            OPERACIONAL                        —
PCNFBASEPREENT             VLISENTAS NUMBER(12,2)                                                                                 Sem descrição            OPERACIONAL                        —
PCNFBASEPREENT            TIPOPREENT  VARCHAR2(1)                                                                                 Sem descrição            OPERACIONAL                        —
PCNFBASEPREENT   DTEXPORTACAOSERVINT         DATE                          Indica a data da exportação para o servidor intermediario.            OPERACIONAL                        —
PCNFBASEPREENT DTIMPORTACAOSERVPRINC         DATE                                Indica a data de importação pelo servidor principal.            OPERACIONAL                        —
PCNFBASEPREENT      EXPORTADOSERVINT  VARCHAR2(1)                                Indica se foi exportado pelo servidor intermediario.            OPERACIONAL                        —
PCNFBASEPREENT    IMPORTADOSERVPRINC  VARCHAR2(1)                                    Indica se foi importado pelo servidor principal.            OPERACIONAL                        —
PCNFBASEPREENT              VLMEXIVA NUMBER(12,2) Valor de IVA informado para NFs de consumo/imobilizado (quando a NF não tem itens).            OPERACIONAL                        —
PCNFBASEPREENT   GERAICMSLIVROFISCAL  VARCHAR2(1)                                                           GERA ICMS NO LIVRO FISCAL            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*