# 📊 Tabela: PCBIONEXOESTADO

### Estrutura de Colunas e Restrições

         Tabela        Coluna Tipo/Tamanho                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBIONEXOESTADO            UF  VARCHAR2(2) ID utilizado para realizar a chamada e identificador na conexão com o VoipMundo    CHAVE PRIMÁRIA (PK)                        —
PCBIONEXOESTADO     CODFILIAL  VARCHAR2(2)                                                                Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCBIONEXOESTADO      CODPRACA  NUMBER(6,0)                                                       Codigo da praça principal            OPERACIONAL                        —
PCBIONEXOESTADO    DTINCLUSAO         DATE                                                    Data de inclusão do registro            OPERACIONAL                        —
PCBIONEXOESTADO CODUSUARIOINC  NUMBER(8,0)                                        Código do usuário que incluiu o registro            OPERACIONAL                        —
PCBIONEXOESTADO   DTALTERACAO         DATE                                            Data da última alteração do registro            OPERACIONAL                        —
PCBIONEXOESTADO CODUSUARIOALT  NUMBER(8,0)                             Código do usuário que alterou por último o registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*