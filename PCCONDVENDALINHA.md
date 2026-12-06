# 📊 Tabela: PCCONDVENDALINHA

### Estrutura de Colunas e Restrições

          Tabela                  Coluna Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONDVENDALINHA        CODCONDICAOVENDA  NUMBER(6,0)                          Código da condição de venda    CHAVE PRIMÁRIA (PK)                        —
PCCONDVENDALINHA           CODLINHAPRAZO  NUMBER(6,0)                             Código da linha de prazo    CHAVE PRIMÁRIA (PK)                        —
PCCONDVENDALINHA                CODPLPAG  NUMBER(4,0)                         Código do plano de pagamento            OPERACIONAL                        —
PCCONDVENDALINHA       PERCDESCBONIFNOTA NUMBER(12,4)          Percentual de desconto de bonificação da NF            OPERACIONAL                        —
PCCONDVENDALINHA          PERCDESCOMNOTA NUMBER(12,4)               Percentual de desconto comercial da NF            OPERACIONAL                        —
PCCONDVENDALINHA          PERCDESCBOLETO NUMBER(12,4)                     Percentual de desconto do Boleto            OPERACIONAL                        —
PCCONDVENDALINHA    TIPOINCIDENCIADESCOM  VARCHAR2(1)           Tipo de incidência da política de desconto            OPERACIONAL                        —
PCCONDVENDALINHA             PERCDESCFIN NUMBER(12,4) Percentual de desconto financeiro por linha de prazo            OPERACIONAL                        —
PCCONDVENDALINHA TIPOVALIDADESCINDUSTRIA  VARCHAR2(1)           Tipo de Validação do Desconto da Indústria            OPERACIONAL                        —
PCCONDVENDALINHA        DESCMAXINDUSTRIA NUMBER(12,4)                         Desconto Máximo da Indústria            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*