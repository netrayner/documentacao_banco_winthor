# 📊 Tabela: PCLOGPREST

### Estrutura de Colunas e Restrições

    Tabela        Coluna Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGPREST          DATA         DATE            Data de exclusão            OPERACIONAL                        —
PCLOGPREST NUMTRANSVENDA NUMBER(10,0)     Núm. Transação de venda            OPERACIONAL                        —
PCLOGPREST        DUPLIC NUMBER(10,0)         Número da duplicata            OPERACIONAL                        —
PCLOGPREST         PREST  VARCHAR2(2)                   Prestação            OPERACIONAL                        —
PCLOGPREST        CODCLI  NUMBER(6,0)           Código do cliente            OPERACIONAL                        —
PCLOGPREST        CODCOB  VARCHAR2(4)          Código da cobrança            OPERACIONAL                        —
PCLOGPREST        DTVENC         DATE      Data vencimento título            OPERACIONAL                        —
PCLOGPREST         VALOR NUMBER(14,2)             Valor do título            OPERACIONAL                        —
PCLOGPREST         DTPAG         DATE Data de pagamento do título            OPERACIONAL                        —
PCLOGPREST         VPAGO NUMBER(14,2)                  Valor pago            OPERACIONAL                        —
PCLOGPREST      PROGRAMA VARCHAR2(80)     Rotina que fez exclusão            OPERACIONAL                        —
PCLOGPREST       USUARIO VARCHAR2(80)         Usuário da exclusão            OPERACIONAL                        —
PCLOGPREST       MAQUINA VARCHAR2(80)         Máquina da exclusão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*