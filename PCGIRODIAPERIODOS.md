# 📊 Tabela: PCGIRODIAPERIODOS

### Estrutura de Colunas e Restrições

           Tabela        Coluna  Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGIRODIAPERIODOS    CODPERIODO   NUMBER(6,0)               Código do período    CHAVE PRIMÁRIA (PK)                        —
PCGIRODIAPERIODOS     DESCRICAO VARCHAR2(100)            Descrição do período            OPERACIONAL                        —
PCGIRODIAPERIODOS       NUMDIAS   NUMBER(6,0)                  Número de dias            OPERACIONAL                        —
PCGIRODIAPERIODOS    DTCADASTRO          DATE                Data de cadastro            OPERACIONAL                        —
PCGIRODIAPERIODOS CODUSUARIOCAD   NUMBER(8,0) Código do usuário que cadastrou            OPERACIONAL                        —
PCGIRODIAPERIODOS   DTALTERACAO          DATE               Data de alteração            OPERACIONAL                        —
PCGIRODIAPERIODOS CODUSUARIOALT   NUMBER(8,0)   Código do usuário que alterou            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*