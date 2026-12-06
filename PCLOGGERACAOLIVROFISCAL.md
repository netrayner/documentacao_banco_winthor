# 📊 Tabela: PCLOGGERACAOLIVROFISCAL

### Estrutura de Colunas e Restrições

                 Tabela      Coluna  Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGGERACAOLIVROFISCAL      CODLOG   NUMBER(8,0)                  Código do Log.    CHAVE PRIMÁRIA (PK)                        —
PCLOGGERACAOLIVROFISCAL        TIPO   VARCHAR2(1)     Tipo de movimentação (E/S).            OPERACIONAL                        —
PCLOGGERACAOLIVROFISCAL   CODFILIAL   VARCHAR2(2)               Código da filial.            OPERACIONAL                        —
PCLOGGERACAOLIVROFISCAL    DTINICIO          DATE        Data inicial de geração.            OPERACIONAL                        —
PCLOGGERACAOLIVROFISCAL       DTFIM          DATE          Data final de geração.            OPERACIONAL                        —
PCLOGGERACAOLIVROFISCAL DATAGERACAO          DATE                Data da geração.            OPERACIONAL                        —
PCLOGGERACAOLIVROFISCAL    TERMINAL VARCHAR2(200)           Terminal de execução.            OPERACIONAL                        —
PCLOGGERACAOLIVROFISCAL  OS_USUARIO  VARCHAR2(30) Usuário do sistema operacional.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*