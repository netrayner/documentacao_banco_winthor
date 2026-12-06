# 📊 Tabela: PCLOGCONFERENCIAFRETE

### Estrutura de Colunas e Restrições

               Tabela        Coluna  Tipo/Tamanho                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGCONFERENCIAFRETE  DATAREGISTRO          DATE                                           Data em que foi executada a alteração            OPERACIONAL                        —
PCLOGCONFERENCIAFRETE    CODUSUARIO   NUMBER(8,0)                                    Código do usuário responsável pela alteração            OPERACIONAL                        —
PCLOGCONFERENCIAFRETE        MOTIVO VARCHAR2(200)                                                             Motivo da alteração            OPERACIONAL                        —
PCLOGCONFERENCIAFRETE           CTE  NUMBER(10,0)                                Número do CTe vinculado ou com financeiro gerado            OPERACIONAL                        —
PCLOGCONFERENCIAFRETE     VINCULADO   VARCHAR2(1) Quando o valor for "S" indica que foi uma vinculação, "N" que foi uma validação            OPERACIONAL                        —
PCLOGCONFERENCIAFRETE    FINANCEIRO   VARCHAR2(1)             Quando o valor for "S" indica que é um log de geração de financeiro            OPERACIONAL                        —
PCLOGCONFERENCIAFRETE VALORANTERIOR  VARCHAR2(10)                                                        Valor antes da alteração            OPERACIONAL                        —
PCLOGCONFERENCIAFRETE    ROTINALANC   VARCHAR2(6)                                                Rotina responsável pelo registro            OPERACIONAL                        —
PCLOGCONFERENCIAFRETE     APLICACAO  VARCHAR2(40)                                       Aplicação utilizada para fazer o registro            OPERACIONAL                        —
PCLOGCONFERENCIAFRETE      TERMINAL  VARCHAR2(40)                                       Terminal utilizado pra o fazer o registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*