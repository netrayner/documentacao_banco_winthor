# 📊 Tabela: PCPRINCIPATIVO

### Estrutura de Colunas e Restrições

        Tabela          Coluna   Tipo/Tamanho                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRINCIPATIVO CODPRINCIPATIVO   NUMBER(10,0)                                                      Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRINCIPATIVO       DESCRICAO  VARCHAR2(100)                                                      Sem descrição            OPERACIONAL                        —
PCPRINCIPATIVO             DCB   VARCHAR2(20)                                                      Sem descrição            OPERACIONAL                        —
PCPRINCIPATIVO      DESCRICAO2 VARCHAR2(1000)                                               DESCRICAO2            OPERACIONAL                        —
PCPRINCIPATIVO      SUBSTANCIA    VARCHAR2(2) Lista de Classificação da Substância do Princípio ativo.            OPERACIONAL                        —
PCPRINCIPATIVO      DTMXSALTER           DATE                                                      Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*