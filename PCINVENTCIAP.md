# 📊 Tabela: PCINVENTCIAP

### Estrutura de Colunas e Restrições

      Tabela             Coluna Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINVENTCIAP      NUMINVENTARIO NUMBER(10,0)                           Número do inventário    CHAVE PRIMÁRIA (PK)                        —
PCINVENTCIAP          CODFILIAL  VARCHAR2(2)                               Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCINVENTCIAP            CODPROD  NUMBER(6,0)                              Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCINVENTCIAP           QTESTGER NUMBER(18,6)                    Quantidade do estoque atual            OPERACIONAL                        —
PCINVENTCIAP         QTCONTAGEM NUMBER(18,6)               Quantidade encontrada do produto            OPERACIONAL                        —
PCINVENTCIAP         DTINCLUSAO         DATE                 Data de inclusão do inventário            OPERACIONAL                        —
PCINVENTCIAP    CODFUNCINCLUSAO  NUMBER(8,0)     Código do usuário que incluiu o inventário            OPERACIONAL                        —
PCINVENTCIAP      DTMODIFICACAO         DATE                            Data de modificação            OPERACIONAL                        —
PCINVENTCIAP CODFUNCMODIFICACAO  NUMBER(8,0)                Código do usuário que modificou            OPERACIONAL                        —
PCINVENTCIAP        DTAPLICACAO         DATE                              Data da aplicação            OPERACIONAL                        —
PCINVENTCIAP   CODFUNCAPLICACAO  NUMBER(8,0) Código do funcionário que aplicou o inventário            OPERACIONAL                        —
PCINVENTCIAP        NUMTRANSENT NUMBER(10,0)          Número de transação de entrada gerado            OPERACIONAL                        —
PCINVENTCIAP      NUMTRANSVENDA NUMBER(10,0)            Número de transação de saída gerado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*