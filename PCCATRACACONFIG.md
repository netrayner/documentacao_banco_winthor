# 📊 Tabela: PCCATRACACONFIG

### Estrutura de Colunas e Restrições

         Tabela           Coluna  Tipo/Tamanho                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCATRACACONFIG           MODELO  VARCHAR2(30)                                       Modelo de catraca            OPERACIONAL                        —
PCCATRACACONFIG        CODFILIAL   VARCHAR2(2)                                        Código da filial            OPERACIONAL                        —
PCCATRACACONFIG        DIRETORIO VARCHAR2(300) Diretório onde será gravando os arquivos de comunicação            OPERACIONAL                        —
PCCATRACACONFIG               IP VARCHAR2(150)             Endereço IP de comunicação com o webservice            OPERACIONAL                        —
PCCATRACACONFIG            PORTA   NUMBER(6,0)                        Porta do endereço de comunicação            OPERACIONAL                        —
PCCATRACACONFIG       OBSERVACAO VARCHAR2(300)                              Observação sobre a catraca            OPERACIONAL                        —
PCCATRACACONFIG            ATIVO   VARCHAR2(1)                                           Catraca ativa            OPERACIONAL                        —
PCCATRACACONFIG       DTCADASTRO          DATE                                        Data de cadastro            OPERACIONAL                        —
PCCATRACACONFIG    CODUSUARIOINC   NUMBER(8,0)                            Código do usuário de incluiu            OPERACIONAL                        —
PCCATRACACONFIG      DTALTERACAO          DATE                                       Data de alteração            OPERACIONAL                        —
PCCATRACACONFIG    CODUSUARIOALT   NUMBER(8,0)                           Código do usuário que alterou            OPERACIONAL                        —
PCCATRACACONFIG       CODCATRACA   NUMBER(6,0)                           Código do cadastro da catraca    CHAVE PRIMÁRIA (PK)                        —
PCCATRACACONFIG RETIRARESPACOXML   VARCHAR2(1)                    Retirar espaço no arquivo XML gerado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*