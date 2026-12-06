# 📊 Tabela: PCPHILIPMORRISAPIEXEC

### Estrutura de Colunas e Restrições

               Tabela             Coluna  Tipo/Tamanho     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPHILIPMORRISAPIEXEC       NUMEROINDICE   NUMBER(9,0)        Número do índice    CHAVE PRIMÁRIA (PK)                        —
PCPHILIPMORRISAPIEXEC        DATAGERACAO          DATE            Data geração            OPERACIONAL                        —
PCPHILIPMORRISAPIEXEC      DATAMOVIMENTO          DATE          Data movimento            OPERACIONAL                        —
PCPHILIPMORRISAPIEXEC CODIGODISTRIBUIDOR  VARCHAR2(10)     Código distribuidor            OPERACIONAL                        —
PCPHILIPMORRISAPIEXEC       LISTAFILIAIS VARCHAR2(255)        Lista de filiais            OPERACIONAL                        —
PCPHILIPMORRISAPIEXEC        CAMINHOJSON VARCHAR2(255) Caminho do arquivo JSON            OPERACIONAL                        —
PCPHILIPMORRISAPIEXEC             STATUS   NUMBER(1,0)         Status do envio            OPERACIONAL                        —
PCPHILIPMORRISAPIEXEC            RETORNO          CLOB        Dados do retorno            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*