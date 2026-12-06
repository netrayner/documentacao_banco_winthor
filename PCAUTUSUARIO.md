# 📊 Tabela: PCAUTUSUARIO

### Estrutura de Colunas e Restrições

      Tabela      Coluna Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAUTUSUARIO      CODCLI  NUMBER(6,0)             Código do cliente PC    CHAVE PRIMÁRIA (PK)               PCAUTLICENCA
PCAUTUSUARIO   CODPERFIL  NUMBER(6,0)       Código do perfil do client    CHAVE PRIMÁRIA (PK)                        —
PCAUTUSUARIO      TIPOBD  VARCHAR2(1) Tipo do banco: Produção ou Teste    CHAVE PRIMÁRIA (PK)                        —
PCAUTUSUARIO  QUANTIDADE  NUMBER(6,0)  Quantidade de acesso por perfil            OPERACIONAL                        —
PCAUTUSUARIO DTEXPIRACAO         DATE      Data de expiração do perfil            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*