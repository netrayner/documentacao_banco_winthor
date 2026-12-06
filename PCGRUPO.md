# 📊 Tabela: PCGRUPO

### Estrutura de Colunas e Restrições

 Tabela                Coluna Tipo/Tamanho                                                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGRUPO              CODGRUPO  NUMBER(4,0)                                                                                      Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCGRUPO                 GRUPO VARCHAR2(40)                                                                                      Sem descrição            OPERACIONAL                        —
PCGRUPO RESTRINGIRNOBALANCETE  VARCHAR2(1) Campo que define a restricao de apresentacao do grupo de conta no balancete (rotina 124)            OPERACIONAL                        —
PCGRUPO      USACONTACONTABIL  VARCHAR2(1)        Campo que define se será obrigatório informar conta contábil na criação da conta.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*