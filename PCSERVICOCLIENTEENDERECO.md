# 📊 Tabela: PCSERVICOCLIENTEENDERECO

### Estrutura de Colunas e Restrições

                  Tabela                       Coluna  Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSERVICOCLIENTEENDERECO                        FONTE VARCHAR2(255)                 Fonte de origem deste endereço            OPERACIONAL                        —
PCSERVICOCLIENTEENDERECO                   LOGRADOURO VARCHAR2(255)                                     Logradouro            OPERACIONAL                        —
PCSERVICOCLIENTEENDERECO                  COMPLEMENTO VARCHAR2(255)                        Complemento do endereço            OPERACIONAL                        —
PCSERVICOCLIENTEENDERECO                       NUMERO  VARCHAR2(50)                                         Número            OPERACIONAL                        —
PCSERVICOCLIENTEENDERECO                       BAIRRO VARCHAR2(255)                Código identificador do serviço            OPERACIONAL                        —
PCSERVICOCLIENTEENDERECO                       CIDADE VARCHAR2(255)                                         Cidade            OPERACIONAL                        —
PCSERVICOCLIENTEENDERECO                       ESTADO VARCHAR2(255)                                         Estado            OPERACIONAL                        —
PCSERVICOCLIENTEENDERECO                          CEP VARCHAR2(255)                                            CEP            OPERACIONAL                        —
PCSERVICOCLIENTEENDERECO                   CODIGOIBGE  NUMBER(10,0)                                    Código ibge            OPERACIONAL                        —
PCSERVICOCLIENTEENDERECO        DATAALTERACAOCADASTRO          DATE       Data de alteração do cadastro de cliente            OPERACIONAL                        —
PCSERVICOCLIENTEENDERECO                  CODENDERECO  NUMBER(10,0)            Código de identificação do endereço    CHAVE PRIMÁRIA (PK)                        —
PCSERVICOCLIENTEENDERECO                   CODCLIENTE  NUMBER(10,0)                Codigo identificador do cliente CHAVE ESTRANGEIRA (FK)           PCSERVICOCLIENTE
PCSERVICOCLIENTEENDERECO RESPONSAVELALTERACAOCADASTRO VARCHAR2(255) Nome do responsavel pela alteração do cadastro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*