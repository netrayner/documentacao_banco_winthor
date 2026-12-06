# 📊 Tabela: PCFWREPOSITORIO

### Estrutura de Colunas e Restrições

         Tabela        Coluna  Tipo/Tamanho   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFWREPOSITORIO       SERVICO VARCHAR2(200)             Descrição    CHAVE PRIMÁRIA (PK)                        —
PCFWREPOSITORIO        VERSAO  VARCHAR2(10)                Versão    CHAVE PRIMÁRIA (PK)                        —
PCFWREPOSITORIO         PATCH   NUMBER(4,0)                 Patch            OPERACIONAL                        —
PCFWREPOSITORIO CRIPTOGRAFADO   VARCHAR2(1)         Criptografado            OPERACIONAL                        —
PCFWREPOSITORIO        SCRIPT          CLOB                Script            OPERACIONAL                        —
PCFWREPOSITORIO    DTINCLUSAO          DATE      Data de inclusão            OPERACIONAL                        —
PCFWREPOSITORIO   DTALTERACAO          DATE     Data de alteração            OPERACIONAL                        —
PCFWREPOSITORIO    ASSINATURA  VARCHAR2(32) Assinautra do serviço            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*