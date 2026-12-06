# 📊 Tabela: PCMETAGARCOM

### Estrutura de Colunas e Restrições

      Tabela                  Coluna Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMETAGARCOM               MATRICULA  NUMBER(8,0)                        Matricula do garçom    CHAVE PRIMÁRIA (PK)                     PCEMPR
PCMETAGARCOM                    DATA         DATE                       Data da movimentação    CHAVE PRIMÁRIA (PK)                        —
PCMETAGARCOM             VLVENDAPREV NUMBER(22,6)             Valor da venda prevista / meta            OPERACIONAL                        —
PCMETAGARCOM                 VLVENDA NUMBER(22,6)                   Valor de venda realizada            OPERACIONAL                        —
PCMETAGARCOM             VLDEVOLUCAO NUMBER(22,6)                         Valor da devolução            OPERACIONAL                        —
PCMETAGARCOM          VLVENDALIQUIDA NUMBER(22,6)                     Valor de venda líquida            OPERACIONAL                        —
PCMETAGARCOM        PRCVENDAATINGIDO NUMBER(18,6)  Percentual da venda atigindo sobre a meta            OPERACIONAL                        —
PCMETAGARCOM           QTCLIENTEPREV NUMBER(10,0)      Quantidade de cliente prevista / meta            OPERACIONAL                        —
PCMETAGARCOM               QTCLIENTE NUMBER(10,0)            Quantidade de cliente realizado            OPERACIONAL                        —
PCMETAGARCOM      PRCCLIENTEATINGIDO NUMBER(18,6) Percentual de cliente atigido sobre a meta            OPERACIONAL                        —
PCMETAGARCOM               QTMIXPREV NUMBER(10,0)    Quatnidade de mix de produto mix / meta            OPERACIONAL                        —
PCMETAGARCOM                   QTMIX NUMBER(10,0)    Quantidade de miex de produto realizado            OPERACIONAL                        —
PCMETAGARCOM          PRCMIXATINGIDO NUMBER(18,6)  Percentual de mix de produto sobre a meta            OPERACIONAL                        —
PCMETAGARCOM           VLTAXASERVICO NUMBER(22,6)                   Valor da taxa do serviço            OPERACIONAL                        —
PCMETAGARCOM PERCCOMISSAOGARCOMGERAL NUMBER(18,6)     Percentual de comissão do garçom geral            OPERACIONAL                        —
PCMETAGARCOM   VLTAXASERVICOCOMISSAO NUMBER(22,6)                    Valor de comissão geral            OPERACIONAL                        —
PCMETAGARCOM  PERCCOMISSAOGARCOMCASA NUMBER(18,6) Percentual de comissão do garçom pela casa            OPERACIONAL                        —
PCMETAGARCOM       VLTAXASERVICOCASA NUMBER(22,6)                     Valor da comissão casa            OPERACIONAL                        —
PCMETAGARCOM              DTCADASTRO         DATE                           Data de cadastro            OPERACIONAL                        —
PCMETAGARCOM              DTALTERADO         DATE                          Data de alteração            OPERACIONAL                        —
PCMETAGARCOM           CODUSUARIOINC  NUMBER(8,0)              Código do usuário de inclusão            OPERACIONAL                        —
PCMETAGARCOM           CODUSUARIOALT  NUMBER(8,0)             Código de usuário de alteração            OPERACIONAL                        —
PCMETAGARCOM              DTAPURACAO         DATE                           Data de apuração            OPERACIONAL                        —
PCMETAGARCOM           CODUSUARIOAPU  NUMBER(8,0)       Código do usuário que fez a apuração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*