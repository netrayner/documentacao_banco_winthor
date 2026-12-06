# 📊 Tabela: PCSOCIO

### Estrutura de Colunas e Restrições

 Tabela        Coluna Tipo/Tamanho                                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSOCIO      CODSOCIO  NUMBER(5,0)                                                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCSOCIO    NOME_SOCIO VARCHAR2(50)                                                                  Sem descrição            OPERACIONAL                        —
PCSOCIO  CNPJ_CPF_CEI VARCHAR2(15) Indica a inscrição do sócio.|Campo do tipo caracter, de tamanho 15.             OPERACIONAL                        —
PCSOCIO            RG VARCHAR2(20)                                                                  Sem descrição            OPERACIONAL                        —
PCSOCIO      ENDERECO VARCHAR2(50)                                                                  Sem descrição            OPERACIONAL                        —
PCSOCIO        BAIRRO VARCHAR2(30)                                                                  Sem descrição            OPERACIONAL                        —
PCSOCIO     CODCIDADE  NUMBER(6,0)                                                                  Sem descrição            OPERACIONAL                        —
PCSOCIO           CEP VARCHAR2(10)                                                                  Sem descrição            OPERACIONAL                        —
PCSOCIO    TELEFONE01 VARCHAR2(13)                                                                  Sem descrição            OPERACIONAL                        —
PCSOCIO    TELEFONE02 VARCHAR2(13)                                                                  Sem descrição            OPERACIONAL                        —
PCSOCIO       CELULAR VARCHAR2(13)                                                                  Sem descrição            OPERACIONAL                        —
PCSOCIO         EMAIL VARCHAR2(70)                                                                  Sem descrição            OPERACIONAL                        —
PCSOCIO REPRESENTANTE      CHAR(1)                                                                  Sem descrição            OPERACIONAL                        —
PCSOCIO         CARGO VARCHAR2(30)                                             Indica o cargo do sócio.            OPERACIONAL                        —
PCSOCIO TIPOINSCRICAO  VARCHAR2(1)                         Indica o tipo da inscrição CNPJ, CPF ou CEI.            OPERACIONAL                        —
PCSOCIO        FUNCAO  VARCHAR2(4)                                                     Função do sócio.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*