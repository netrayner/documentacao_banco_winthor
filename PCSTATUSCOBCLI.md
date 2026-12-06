# 📊 Tabela: PCSTATUSCOBCLI

### Estrutura de Colunas e Restrições

        Tabela       Coluna Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSTATUSCOBCLI CODSTATUSCOB  NUMBER(4,0)                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCSTATUSCOBCLI    STATUSCOB VARCHAR2(40)                                                       Sem descrição            OPERACIONAL                        —
PCSTATUSCOBCLI         TIPO  VARCHAR2(1) Definir o status da cobrança em produtivo ou improdutivo.            OPERACIONAL                        —
PCSTATUSCOBCLI    EXIGEDATA  VARCHAR2(1)        Define se a cobrança exige data de retorno ou não.            OPERACIONAL                        —
PCSTATUSCOBCLI   PRIORIDADE  NUMBER(6,0)                Define a prioridade do status de cobrança.            OPERACIONAL                        —
PCSTATUSCOBCLI  DIASRETORNO  NUMBER(6,0)           Indica o número de dias de retorno da cobrança.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*