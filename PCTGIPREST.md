# 📊 Tabela: PCTGIPREST

### Estrutura de Colunas e Restrições

    Tabela            Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTGIPREST            STATUS VARCHAR2(100)       Status do título com a integração TGI            OPERACIONAL                        —
PCTGIPREST           DTENVIO          DATE Data de envio do título para integração TGI            OPERACIONAL                        —
PCTGIPREST         DTRETORNO          DATE Data de retorno do título da integração TGI            OPERACIONAL                        —
PCTGIPREST       SOLICITACAO  NUMBER(10,0)                       Número da solicitação            OPERACIONAL                        —
PCTGIPREST     NUMTRANSVENDA  NUMBER(10,0)               Número da transação de vendas            OPERACIONAL                        —
PCTGIPREST             PREST   VARCHAR2(2)                         Prestação do título            OPERACIONAL                        —
PCTGIPREST PROTOCOLOPOSTAGEM VARCHAR2(100)                Protocolo de postagem do Tgi            OPERACIONAL                        —
PCTGIPREST     DATAPROTOCOLO          DATE                    Data do protocolo do Tgi            OPERACIONAL                        —
PCTGIPREST            CUSTAS  NUMBER(18,6)                     Valor da despesa do Tgi            OPERACIONAL                        —
PCTGIPREST      PROTOCOLOQWA VARCHAR2(100)                 Protocolo do sistema do Tgi            OPERACIONAL                        —
PCTGIPREST      CODTITULOQWA  VARCHAR2(20)           Chave única para o sistema do Tgi            OPERACIONAL                        —
PCTGIPREST     CODOCORRENCIA   VARCHAR2(5)     Código da ocorrência informado pelo Tgi            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*