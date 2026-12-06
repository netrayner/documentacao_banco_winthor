# 📊 Tabela: PCRELITEM

### Estrutura de Colunas e Restrições

   Tabela               Coluna  Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRELITEM              CODITEM   NUMBER(8,0)                                           Código do Item.    CHAVE PRIMÁRIA (PK)                        —
PCRELITEM             CODGRUPO   NUMBER(8,0)                                          Código do Grupo.            OPERACIONAL                        —
PCRELITEM                ORDEM   NUMBER(3,0)                                            Ordem do Item.            OPERACIONAL                        —
PCRELITEM            DESCRICAO  VARCHAR2(80)                                                Descrição.            OPERACIONAL                        —
PCRELITEM        TIPOMOVIMENTO   VARCHAR2(1)                                           Tipo Movimento.            OPERACIONAL                        —
PCRELITEM     CRITERIO_ESPECIE   VARCHAR2(2)                                          Critério Espécie            OPERACIONAL                        —
PCRELITEM       CRITERIO_SERIE   VARCHAR2(2)                                   Indica o critério série            OPERACIONAL                        —
PCRELITEM  CRITERIO_TIPOPESSOA   VARCHAR2(1)                                      Critério Tipo Pessoa            OPERACIONAL                        —
PCRELITEM    CRITERIO_OPERACAO   VARCHAR2(1)                                         Critério Operação            OPERACIONAL                        —
PCRELITEM        CRITERIO_CFOP  VARCHAR2(10)                                             Critério CFOP            OPERACIONAL                        —
PCRELITEM           LISTA_CFOP  VARCHAR2(80)                                            Lista de CFOPs            OPERACIONAL                        —
PCRELITEM    CRITERIO_ALIQUOTA  VARCHAR2(10)                                         Critério Aliquota            OPERACIONAL                        —
PCRELITEM       LISTA_ALIQUOTA  VARCHAR2(80)                                       Lista de Alíquotas.            OPERACIONAL                        —
PCRELITEM     VLCONTABILMANUAL  NUMBER(16,2)                                       Vl.Contábil Manual.            OPERACIONAL                        —
PCRELITEM         VLBASEMANUAL  NUMBER(16,2)                                           Vl.Base Manual.            OPERACIONAL                        —
PCRELITEM         VLICMSMANUAL  NUMBER(16,2)                                           Vl.ICMS Manual.            OPERACIONAL                        —
PCRELITEM     EXPRESSAO_VLICMS VARCHAR2(200)            Indica o campo que guarda a expressão de ICMS.            OPERACIONAL                        —
PCRELITEM     EXPRESSAO_VLBASE VARCHAR2(200) Indica o campo que guarda a expressão da base de calculo.            OPERACIONAL                        —
PCRELITEM EXPRESSAO_VLCONTABIL VARCHAR2(200)  Indica o campo que guarda a expressão do valor contábil.            OPERACIONAL                        —
PCRELITEM             NEGATIVO   VARCHAR2(1)                   Indica se converte o valor em negativo.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*