# 📊 Tabela: PCCONFIGCAMPANHA

### Estrutura de Colunas e Restrições

          Tabela      Coluna Tipo/Tamanho                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFIGCAMPANHA      CODIGO  NUMBER(4,0)                   Código da configuração de campanha.    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGCAMPANHA    TIPOMETA  VARCHAR2(2)                                         Tipo de meta.    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGCAMPANHA      COLUNA VARCHAR2(32)                                   Coluna do critério.    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGCAMPANHA OBRIGATORIO  VARCHAR2(2) Indica se o critério e obrigatório ou não na apuração            OPERACIONAL                        —
PCCONFIGCAMPANHA  DTMXSALTER         DATE                                                   Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*