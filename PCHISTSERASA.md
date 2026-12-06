# 📊 Tabela: PCHISTSERASA

### Estrutura de Colunas e Restrições

      Tabela              Coluna  Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTSERASA                DATA          DATE                    Data de registro            OPERACIONAL                        —
PCHISTSERASA             USUARIO VARCHAR2(100)                             Usuário            OPERACIONAL                        —
PCHISTSERASA             MAQUINA VARCHAR2(100)                  Máquina do usuário            OPERACIONAL                        —
PCHISTSERASA              ROTINA VARCHAR2(100)         Rotina que inseriu registro            OPERACIONAL                        —
PCHISTSERASA       NUMTRANSVENDA  NUMBER(10,0)                  Transação de venda            OPERACIONAL                        —
PCHISTSERASA               PREST   VARCHAR2(2)                           Prestação            OPERACIONAL                        —
PCHISTSERASA              CODCLI   NUMBER(6,0)                   Código do Cliente            OPERACIONAL                        —
PCHISTSERASA                TIPO  VARCHAR2(20)     Inclusão / Alteração / Exclusão            OPERACIONAL                        —
PCHISTSERASA       DTENVIOSERASA          DATE             Data de envio ao Serasa            OPERACIONAL                        —
PCHISTSERASA    DTENVIOSERASAANT          DATE    Data de envio ao Serasa Anterior            OPERACIONAL                        —
PCHISTSERASA    DTRETIRADASERASA          DATE          Data de exclusão do Serasa            OPERACIONAL                        —
PCHISTSERASA DTRETIRADASERASAANT          DATE Data de exclusão do Serasa Anterior            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*