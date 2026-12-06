# 📊 Tabela: PCLOGALTCLI

### Estrutura de Colunas e Restrições

     Tabela      Coluna Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGALTCLI   MATRICULA  NUMBER(8,0)                                             Sem descrição            OPERACIONAL                        —
PCLOGALTCLI      CODCLI  NUMBER(6,0)                                             Sem descrição            OPERACIONAL                        —
PCLOGALTCLI DTALTERACAO         DATE                                             Sem descrição            OPERACIONAL                        —
PCLOGALTCLI      ROTINA VARCHAR2(40)                                          Rotina            OPERACIONAL                        —
PCLOGALTCLI         OBS VARCHAR2(40)                                     Observação.            OPERACIONAL                        —
PCLOGALTCLI       CAMPO VARCHAR2(30)                    Nome campo que foi alterado.            OPERACIONAL                        —
PCLOGALTCLI    VALORANT         CLOB     Valor anterior do campo antes da alteração.            OPERACIONAL                        —
PCLOGALTCLI    VALORATU         CLOB                           Valor atual do campo.            OPERACIONAL                        —
PCLOGALTCLI     CODFUNC  NUMBER(8,0) Código do funcionario que realizou a alteração.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*