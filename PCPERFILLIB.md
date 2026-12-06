# 📊 Tabela: PCPERFILLIB

### Estrutura de Colunas e Restrições

     Tabela      Coluna Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPERFILLIB    PERFILID NUMBER(10,0)                                 ID do Perfil    CHAVE PRIMÁRIA (PK)                   PCPERFIL
PCPERFILLIB   CODTABELA NUMBER(22,0)                             Código da Tabela    CHAVE PRIMÁRIA (PK)                        —
PCPERFILLIB     CODIGON NUMBER(22,0)                              Código Numérico    CHAVE PRIMÁRIA (PK)                        —
PCPERFILLIB     CODIGOA VARCHAR2(40)                           Código do Cadastro    CHAVE PRIMÁRIA (PK)                        —
PCPERFILLIB CODFUNC_LIB NUMBER(22,0) Matrícula do Usuário que efetuou a liberação            OPERACIONAL                        —
PCPERFILLIB     DATALIB TIMESTAMP(6)                            Data da Liberação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*