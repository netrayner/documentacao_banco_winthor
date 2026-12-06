# 📊 Tabela: PCAUTLICENCA

### Estrutura de Colunas e Restrições

      Tabela          Coluna Tipo/Tamanho                                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAUTLICENCA          CODCLI  NUMBER(6,0)                                                       Código do cliente PC    CHAVE PRIMÁRIA (PK)                        —
PCAUTLICENCA IDBANCOPRODUCAO VARCHAR2(50)                                           ID do banco de dados de produção            OPERACIONAL                        —
PCAUTLICENCA    IDBANCOTESTE VARCHAR2(50)                                              ID do banco de dados de teste            OPERACIONAL                        —
PCAUTLICENCA          DTCNPJ         DATE                              Data de expiração do CNPJ não registros na PC            OPERACIONAL                        —
PCAUTLICENCA   PERIODICIDADE  NUMBER(6,0) Periodicidade que será feito a atualização dos dados da licença no cliente            OPERACIONAL                        —
PCAUTLICENCA     TIPOCLIENTE VARCHAR2(15)                                                Tipo de cliente / Categoria            OPERACIONAL                        —
PCAUTLICENCA      TIPOVERSAO  NUMBER(1,0)                               Tipo da versão das rotintas (Aberto/Fechado)            OPERACIONAL                        —
PCAUTLICENCA     RAZAOSOCIAL VARCHAR2(60)                                                    Razão social do cliente            OPERACIONAL                        —
PCAUTLICENCA    NOMEFANTASIA VARCHAR2(40)                                                              Nome fantasia            OPERACIONAL                        —
PCAUTLICENCA          CIDADE VARCHAR2(15)                                                                     Cidade            OPERACIONAL                        —
PCAUTLICENCA          ESTADO  VARCHAR2(2)                                                                        Sem descrição            OPERACIONAL                        —
PCAUTLICENCA     DTEXPIRACAO         DATE                                                             Data Expiração            OPERACIONAL                        —
PCAUTLICENCA      DTEXCLUSAO         DATE                                                                        Sem descrição            OPERACIONAL                        —
PCAUTLICENCA     DLLGERADORA  NUMBER(4,0)                                                                        Sem descrição            OPERACIONAL                        —
PCAUTLICENCA   IDBANCOTESTE2 VARCHAR2(40)                                                                        Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*