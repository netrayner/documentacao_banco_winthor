# 📊 Tabela: PCOCORBCI

### Estrutura de Colunas e Restrições

   Tabela           Coluna Tipo/Tamanho                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCOCORBCI         NUMBANCO  NUMBER(4,0)                                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCOCORBCI    CODOCORRENCIA  VARCHAR2(2)                                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCOCORBCI CODSUBOCORRENCIA  VARCHAR2(4)                                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCOCORBCI        DESCRICAO VARCHAR2(80)                                                                       Sem descrição            OPERACIONAL                        —
PCOCORBCI        TIPOOCORR  NUMBER(3,0)                                    Indica o tipo da ocorrência magnética.    CHAVE PRIMÁRIA (PK)                        —
PCOCORBCI         CODBANCO  NUMBER(4,0)                                             Código do Banco da Ocorrência            OPERACIONAL                        —
PCOCORBCI         CARTORIO  VARCHAR2(1)     Usado quando o banco retorna na subocorrencia se deve cobrar cartório            OPERACIONAL                        —
PCOCORBCI         PROTESTO  VARCHAR2(1) Usado quando o banco retorna na subocorrencia se o título foi protestado.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*