# 📊 Tabela: PCHIST

### Estrutura de Colunas e Restrições

Tabela     Coluna Tipo/Tamanho                                                                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHIST    CODHIST  NUMBER(4,0)                                                                                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCHIST  HISTORICO VARCHAR2(40)                                                                                                  Sem descrição            OPERACIONAL                        —
PCHIST       TIPO  VARCHAR2(1)                                                                                                  Sem descrição            OPERACIONAL                        —
PCHIST    EXPORTA  VARCHAR2(1) Indica se os clientes bloqueados com este histórico serão ou não exportados para o força de vendas.             OPERACIONAL                        —
PCHIST DTMXSALTER         DATE                                                                                                  Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*