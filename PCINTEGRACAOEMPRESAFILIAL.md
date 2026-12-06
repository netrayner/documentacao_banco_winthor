# 📊 Tabela: PCINTEGRACAOEMPRESAFILIAL

### Estrutura de Colunas e Restrições

                   Tabela                Coluna  Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOEMPRESAFILIAL                  NOME VARCHAR2(255)                                           Nome da filial.            OPERACIONAL                        —
PCINTEGRACAOEMPRESAFILIAL                    ID  NUMBER(10,0)                                 Chave primária da tabela.    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRACAOEMPRESAFILIAL      CODEMPRESAFILIAL VARCHAR2(255)                                         Código da filial.            OPERACIONAL                        —
PCINTEGRACAOEMPRESAFILIAL      CODFILIALEXTERNO VARCHAR2(255)                                 Código externo da filial.            OPERACIONAL                        —
PCINTEGRACAOEMPRESAFILIAL                 ATIVO   VARCHAR2(1)                     Indica se a filial está ativa ou não.            OPERACIONAL                        —
PCINTEGRACAOEMPRESAFILIAL               URLBASE VARCHAR2(512)                                       URL base da filial.            OPERACIONAL                        —
PCINTEGRACAOEMPRESAFILIAL          REFRESHTOKEN          CLOB                                  Refhesh Token da filial.            OPERACIONAL                        —
PCINTEGRACAOEMPRESAFILIAL           ACCESSTOKEN          CLOB                                   Access Token da filial.            OPERACIONAL                        —
PCINTEGRACAOEMPRESAFILIAL ACCESSTOKENEXPIRESINT  NUMBER(10,0)                              Tempo de expiração do token.            OPERACIONAL                        —
PCINTEGRACAOEMPRESAFILIAL             DTCRIACAO          DATE                              Data de criação do registro.            OPERACIONAL                        —
PCINTEGRACAOEMPRESAFILIAL         DTATUALIZACAO          DATE                          Data de atualização do registro.            OPERACIONAL                        —
PCINTEGRACAOEMPRESAFILIAL    DTSOLICITACAOTOKEN          DATE                             Data de solicitação do token.            OPERACIONAL                        —
PCINTEGRACAOEMPRESAFILIAL             IDEMPRESA  NUMBER(10,0) Chave estrangeira para a tabela PCINTEGRACAODADOSEMPRESA. CHAVE ESTRANGEIRA (FK)   PCINTEGRACAODADOSEMPRESA

---
*Documentação gerada automaticamente.*