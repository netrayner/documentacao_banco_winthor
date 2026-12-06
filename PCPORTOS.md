# 📊 Tabela: PCPORTOS

### Estrutura de Colunas e Restrições

  Tabela              Coluna  Tipo/Tamanho                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPORTOS            CODPORTO  NUMBER(10,0)                                           Código do Porto.    CHAVE PRIMÁRIA (PK)                        —
PCPORTOS           DESCRICAO  VARCHAR2(40)                                        Descrição do Porto.            OPERACIONAL                        —
PCPORTOS               SIGLA   VARCHAR2(5)                                            Sigla do Porto.            OPERACIONAL                        —
PCPORTOS         CODSISCOMEX  NUMBER(10,0)                                  Código SISCOMEX do Porto.            OPERACIONAL                        —
PCPORTOS            ENDERECO  VARCHAR2(40)                                         Endereço do Porto.            OPERACIONAL                        —
PCPORTOS           CODCIDADE  NUMBER(10,0)                                           Cidade do Porto.            OPERACIONAL                        —
PCPORTOS                  UF   VARCHAR2(2)                                           Estado do Porto.            OPERACIONAL                        —
PCPORTOS                 CEP   NUMBER(8,0)                                              CEP do Porto.            OPERACIONAL                        —
PCPORTOS             CODPAIS  NUMBER(10,0)                                             País do Porto.            OPERACIONAL                        —
PCPORTOS            TELEFONE  NUMBER(10,0)                                         Telefone do Porto.            OPERACIONAL                        —
PCPORTOS                 FAX  NUMBER(10,0)                                              Fax do Porto.            OPERACIONAL                        —
PCPORTOS               EMAIL VARCHAR2(100)                                            Email do Porto.            OPERACIONAL                        —
PCPORTOS             CONTATO  VARCHAR2(40)                                          Contato do Porto.            OPERACIONAL                        —
PCPORTOS        UNRECFEDNOME  VARCHAR2(40)               Nome da Unidade da Receita Federal do Porto.            OPERACIONAL                        —
PCPORTOS       UNRECFEDSIGLA   VARCHAR2(5)              Sigla da Unidade da Receita Federal do Porto.            OPERACIONAL                        —
PCPORTOS UNRECFEDCODSISCOMEX  NUMBER(10,0)    Código SISCOMEX da Unidade da Receita Federal do Porto.            OPERACIONAL                        —
PCPORTOS           CODFORNEC   NUMBER(6,0) Código do fornecedor responsável pelo armazém alfandegário            OPERACIONAL                        —
PCPORTOS         RAZAOSOCIAL  VARCHAR2(60)                                              Razão Social.            OPERACIONAL                        —
PCPORTOS                  IE  VARCHAR2(14)                                        Inscrição Estadual.            OPERACIONAL                        —
PCPORTOS            CNPJ_CPF  VARCHAR2(14)                                               Cnpj ou CPF.            OPERACIONAL                        —
PCPORTOS              NUMERO  VARCHAR2(60)                                           Número do Porto.            OPERACIONAL                        —
PCPORTOS         COMPLEMENTO  VARCHAR2(60)                                      Complemento do Porto.            OPERACIONAL                        —
PCPORTOS              BAIRRO  VARCHAR2(60)                                           Bairro do Porto.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*