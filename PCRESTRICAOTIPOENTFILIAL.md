# 📊 Tabela: PCRESTRICAOTIPOENTFILIAL

### Estrutura de Colunas e Restrições

                  Tabela         Coluna Tipo/Tamanho                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRESTRICAOTIPOENTFILIAL      CODFILIAL  VARCHAR2(2) Código da filial para restrição do tipo de entrega            OPERACIONAL                        —
PCRESTRICAOTIPOENTFILIAL    TIPOENTREGA  VARCHAR2(2)            Restrição de tipo de entrega por filial            OPERACIONAL                        —
PCRESTRICAOTIPOENTFILIAL       PERMITIR  VARCHAR2(1)        Permitir ou não o tipo de entrega na filial            OPERACIONAL                        —
PCRESTRICAOTIPOENTFILIAL        CODPROD  NUMBER(6,0)                                  Código do produto            OPERACIONAL                        —
PCRESTRICAOTIPOENTFILIAL VENDAASSISTIDA  VARCHAR2(1)                      Informar se é Venda assistida            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*