# 📊 Tabela: PCINTEGRACAOCONTRATODIGITAL

### Estrutura de Colunas e Restrições

                     Tabela        Coluna  Tipo/Tamanho                                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOCONTRATODIGITAL            ID  NUMBER(20,0)                                                                      Chave primária da tabela    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRACAOCONTRATODIGITAL   INFORMACOES          CLOB Informações referentes ao contrato, preferencialmente criptografadas para evitar modificações            OPERACIONAL                        —
PCINTEGRACAOCONTRATODIGITAL   DATACRIACAO          DATE                                                          Data de criação do registro no banco            OPERACIONAL                        —
PCINTEGRACAOCONTRATODIGITAL      CONTEUDO          BLOB                                                                          Conteúdo do contrato            OPERACIONAL                        —
PCINTEGRACAOCONTRATODIGITAL       PRODUTO VARCHAR2(100)                                                               Aplicação referente ao contrato            OPERACIONAL                        —
PCINTEGRACAOCONTRATODIGITAL        VERSAO  VARCHAR2(30)                                                                            Versão do contrato            OPERACIONAL                        —
PCINTEGRACAOCONTRATODIGITAL        ACEITE VARCHAR2(100)                                           Aceite do contrato, preferencialmente criptografado            OPERACIONAL                        —
PCINTEGRACAOCONTRATODIGITAL    DATAACEITE VARCHAR2(100)                                   Data do aceite do contrato, preferencialmente criptografado            OPERACIONAL                        —
PCINTEGRACAOCONTRATODIGITAL USUARIOACEITE VARCHAR2(100)       Matricula do usuário do WinThor que aceitou o contrato, preferencialmente criptografado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*