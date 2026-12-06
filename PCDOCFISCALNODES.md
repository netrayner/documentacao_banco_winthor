# 📊 Tabela: PCDOCFISCALNODES

### Estrutura de Colunas e Restrições

          Tabela       Coluna Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCFISCALNODES           IP VARCHAR2(15)          IP da máquina onde está o DocFiscal    CHAVE PRIMÁRIA (PK)                        —
PCDOCFISCALNODES     HOSTNAME VARCHAR2(60)       Nome da máquina onde está o DocFiscal.    CHAVE PRIMÁRIA (PK)                        —
PCDOCFISCALNODES         PORT  NUMBER(5,0)    Porta em que a instancia do esta rodando.            OPERACIONAL                        —
PCDOCFISCALNODES DATA_STARTUP         DATE Data e Hora que instancia entrou no cluster.            OPERACIONAL                        —
PCDOCFISCALNODES       STATUS  VARCHAR2(7)             Situação do perfil da instancia.            OPERACIONAL                        —
PCDOCFISCALNODES       PERFIL  VARCHAR2(6)      Indica qual perfil a instancia assumiu.            OPERACIONAL                        —
PCDOCFISCALNODES   DATASTATUS         DATE     Data e hora que o status foi atualizado.            OPERACIONAL                        —
PCDOCFISCALNODES   LAST_CHECK         DATE              Data e hora da última checagem.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*