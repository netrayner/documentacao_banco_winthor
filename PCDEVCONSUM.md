# 📊 Tabela: PCDEVCONSUM

### Estrutura de Colunas e Restrições

     Tabela      Coluna  Tipo/Tamanho                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDEVCONSUM NUMTRANSENT  NUMBER(10,0)                                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCDEVCONSUM     CLIENTE  VARCHAR2(60)                                                        Sem descrição            OPERACIONAL                        —
PCDEVCONSUM         CGC  VARCHAR2(18)                                                        Sem descrição            OPERACIONAL                        —
PCDEVCONSUM    ENDERECO  VARCHAR2(40)                                                        Sem descrição            OPERACIONAL                        —
PCDEVCONSUM      BAIRRO  VARCHAR2(40)                                                        Sem descrição            OPERACIONAL                        —
PCDEVCONSUM    TELEFONE  VARCHAR2(13)                                                        Sem descrição            OPERACIONAL                        —
PCDEVCONSUM      CIDADE  VARCHAR2(15)                                                        Sem descrição            OPERACIONAL                        —
PCDEVCONSUM          UF   VARCHAR2(2)                                                        Sem descrição            OPERACIONAL                        —
PCDEVCONSUM         CEP   VARCHAR2(9)                                                        Sem descrição            OPERACIONAL                        —
PCDEVCONSUM          IE  VARCHAR2(15)                                                        Sem descrição            OPERACIONAL                        —
PCDEVCONSUM         OBS VARCHAR2(100)                                                        Sem descrição            OPERACIONAL                        —
PCDEVCONSUM       EMAIL VARCHAR2(100)                                       Endereço de e-mail.             OPERACIONAL                        —
PCDEVCONSUM   CODCIDADE   NUMBER(6,0) Indica o código da cidade de acordo com a tabela PCCIDADE.            OPERACIONAL                        —
PCDEVCONSUM      NUMERO   VARCHAR2(6)                                       Número da residencia            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*