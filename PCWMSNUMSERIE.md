# 📊 Tabela: PCWMSNUMSERIE

### Estrutura de Colunas e Restrições

       Tabela       Coluna Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWMSNUMSERIE        NUMOS NUMBER(20,0)                      Indica o número da ordem de serviço.            OPERACIONAL                        —
PCWMSNUMSERIE      CODPROD  NUMBER(6,0)           Indica o código do produto da ordem de serviço.            OPERACIONAL                        —
PCWMSNUMSERIE         DATA         DATE                  Indica a data do lançamento do registro.            OPERACIONAL                        —
PCWMSNUMSERIE    CODFILIAL  VARCHAR2(2)                      Indica a filial da ordem de serviço.            OPERACIONAL                        —
PCWMSNUMSERIE  NUMEROSERIE VARCHAR2(50)  Indica o número de série do produto da ordem de serviço.            OPERACIONAL                        —
PCWMSNUMSERIE DTEXPORTACAO         DATE Indica a data da exportação do registro pela rotina 1742.            OPERACIONAL                        —
PCWMSNUMSERIE     SEMAFORO  NUMBER(1,0)                          Indica o controle de exportação.            OPERACIONAL                        —
PCWMSNUMSERIE           QT NUMBER(20,8)                   Campo referente a quantidade para serie            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*