# 📊 Tabela: PCDESCONTOCATEGORIA

### Estrutura de Colunas e Restrições

             Tabela            Coluna  Tipo/Tamanho                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDESCONTOCATEGORIA            CODIGO  NUMBER(10,0)                                Código da campanha de desconto            OPERACIONAL                        —
PCDESCONTOCATEGORIA               SEQ  NUMBER(10,0)                            IDENTIFICADOR DA FAIXA DE DESCONTO            OPERACIONAL                        —
PCDESCONTOCATEGORIA              TIPO VARCHAR2(100)                                     Tipo de regra de desconto            OPERACIONAL                        —
PCDESCONTOCATEGORIA         TIPOVALOR  NUMBER(12,6)                                    Valor da regra de desconto            OPERACIONAL                        —
PCDESCONTOCATEGORIA          PERCDESC  NUMBER(12,6)                                        percentual de desconto            OPERACIONAL                        —
PCDESCONTOCATEGORIA   INICIOINTERVALO  NUMBER(12,6)                               Início do intervalo de desconto            OPERACIONAL                        —
PCDESCONTOCATEGORIA      FIMINTERVALO  NUMBER(12,6)                                  Fim do intervalo de desconto            OPERACIONAL                        —
PCDESCONTOCATEGORIA   EMBALAGEM_UNICA   VARCHAR2(1) Indica se a campanha valida a unidade comum entre os produtos            OPERACIONAL                        —
PCDESCONTOCATEGORIA UNIDADE_EMBALAGEM   VARCHAR2(2)           Indica qual a unidade comum entre todos os produtos            OPERACIONAL                        —
PCDESCONTOCATEGORIA        DTMXSALTER          DATE                                                           Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*