# 📊 Tabela: PCLOGCALCULOFRETE

### Estrutura de Colunas e Restrições

           Tabela         Coluna  Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGCALCULOFRETE   DATAREGISTRO          DATE        Data em que foi executada a alteração            OPERACIONAL                        —
PCLOGCALCULOFRETE     CODUSUARIO   NUMBER(8,0) Código do usuário responsável pela alteração            OPERACIONAL                        —
PCLOGCALCULOFRETE         NUMCAR  NUMBER(10,0)                       Número do carregamento            OPERACIONAL                        —
PCLOGCALCULOFRETE     CODCALCULO  NUMBER(10,0)                   Código do cálculo de frete            OPERACIONAL                        —
PCLOGCALCULOFRETE COLUNAALTERADA  VARCHAR2(30)                      Coluna que foi alterada            OPERACIONAL                        —
PCLOGCALCULOFRETE  VALORANTERIOR  VARCHAR2(10)                     Valor antes da alteração            OPERACIONAL                        —
PCLOGCALCULOFRETE     VALORATUAL  VARCHAR2(10)                       Valor após a alteração            OPERACIONAL                        —
PCLOGCALCULOFRETE         MOTIVO VARCHAR2(200)                          Motivo da alteração            OPERACIONAL                        —
PCLOGCALCULOFRETE     ROTINALANC   VARCHAR2(6)             Rotina responsável pelo registro            OPERACIONAL                        —
PCLOGCALCULOFRETE      APLICACAO  VARCHAR2(40)    Aplicação utilizada para fazer o registro            OPERACIONAL                        —
PCLOGCALCULOFRETE       TERMINAL  VARCHAR2(40)    Terminal utilizado pra o fazer o registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*