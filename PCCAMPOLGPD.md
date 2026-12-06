# 📊 Tabela: PCCAMPOLGPD

### Estrutura de Colunas e Restrições

     Tabela        Coluna  Tipo/Tamanho                                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCAMPOLGPD      CODCAMPO   NUMBER(8,0)                                                                           Identificador único    CHAVE PRIMÁRIA (PK)                        —
PCCAMPOLGPD     CODTABELA   NUMBER(8,0)                                                   Código que referência a tabela PCTABELALGPD CHAVE ESTRANGEIRA (FK)               PCTABELALGPD
PCCAMPOLGPD  CODGRUPODADO   NUMBER(8,0)                                                Código que referência a tabela PCGRUPODADOLGPD CHAVE ESTRANGEIRA (FK)            PCGRUPODADOLGPD
PCCAMPOLGPD     DESCRICAO VARCHAR2(200)                                                                   Descrição do label do campo            OPERACIONAL                        —
PCCAMPOLGPD JUSTIFICATIVA VARCHAR2(200)                                                       Justificativa porque o dado é utilizado            OPERACIONAL                        —
PCCAMPOLGPD         CAMPO  VARCHAR2(40)                                                              Nome do campo elegível para LGPD            OPERACIONAL                        —
PCCAMPOLGPD CLASSIFICACAO VARCHAR2(100) "Classificação da informação:  (Execução e contrato, Consentimento, Obrigação legal, Outros)"            OPERACIONAL                        —
PCCAMPOLGPD     ANONIMIZA   VARCHAR2(1)                                                             Identifica se anoniminiza o campo            OPERACIONAL                        —
PCCAMPOLGPD          HASH  VARCHAR2(32)                                                      Hash para garantir a fidelidade do dados            OPERACIONAL                        —
PCCAMPOLGPD     MATRICULA   NUMBER(8,0)                                          Código da matrícula do usuário que gravou o registro            OPERACIONAL                        —
PCCAMPOLGPD      DATAHORA          DATE                                                           Data e hora da gravação do registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*