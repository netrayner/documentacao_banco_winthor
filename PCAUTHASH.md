# 📊 Tabela: PCAUTHASH

### Estrutura de Colunas e Restrições

   Tabela         Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAUTHASH         CODCLI  NUMBER(6,0)              Código do cliente PC    CHAVE PRIMÁRIA (PK)               PCAUTLICENCA
PCAUTHASH     AUTLICENCA VARCHAR2(32) Tabela de autenticação de Licença            OPERACIONAL                        —
PCAUTHASH        AUTCNPJ VARCHAR2(32)    Tabela de autenticação de CNPJ            OPERACIONAL                        —
PCAUTHASH     AUTUSUARIO VARCHAR2(32) Tabela de autenticação de usuário            OPERACIONAL                        —
PCAUTHASH      AUTPERFIL VARCHAR2(32)  Tabela de autenticação de perfil            OPERACIONAL                        —
PCAUTHASH     CODIGOHASH VARCHAR2(32)                               Sem descrição            OPERACIONAL                        —
PCAUTHASH CODIGOHASHFULL VARCHAR2(32)                               Sem descrição            OPERACIONAL                        —
PCAUTHASH   AUTPARAMETRO VARCHAR2(32)                               Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*