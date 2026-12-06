# 📊 Tabela: PCDEVAVARIAC

### Estrutura de Colunas e Restrições

      Tabela          Coluna Tipo/Tamanho                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDEVAVARIAC   NUMTRANSVENDA NUMBER(10,0)                               Transação de saída avaria.    CHAVE PRIMÁRIA (PK)                        —
PCDEVAVARIAC       CODFORNEC  NUMBER(6,0)                             Código fornecedor a devolver            OPERACIONAL                        —
PCDEVAVARIAC            DATA         DATE                    Data/hora da geração da pré-devolução            OPERACIONAL                        —
PCDEVAVARIAC       CODFILIAL  VARCHAR2(2)                                                      Sem descrição            OPERACIONAL                        —
PCDEVAVARIAC     CODFUNCLANC  NUMBER(8,0)                      Código do funcionário de lançamento            OPERACIONAL                        —
PCDEVAVARIAC      ROTINALANC  NUMBER(6,0)                           Código da rotina de lançamento            OPERACIONAL                        —
PCDEVAVARIAC  CODGRUPOAVARIA  NUMBER(6,0)                                     Cód. Grupo de Avaria            OPERACIONAL                        —
PCDEVAVARIAC      NUMREMESSA NUMBER(10,0) Número de remessa ao fornecedor do processo de garantia;            OPERACIONAL                        —
PCDEVAVARIAC DTEXPORTACAOWMS         DATE                                Data da exportação do WMS            OPERACIONAL                        —
PCDEVAVARIAC DTIMPORTACAOWMS         DATE                                Data de importação do WMS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*