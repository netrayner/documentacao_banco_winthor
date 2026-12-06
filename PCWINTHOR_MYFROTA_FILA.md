# 📊 Tabela: PCWINTHOR_MYFROTA_FILA

### Estrutura de Colunas e Restrições

                Tabela       Coluna Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWINTHOR_MYFROTA_FILA DATAINCLFILA TIMESTAMP(6)              Data de inclusão do registro.            OPERACIONAL                        —
PCWINTHOR_MYFROTA_FILA        CHAVE          RAW            A chave única desta requisição.            OPERACIONAL                        —
PCWINTHOR_MYFROTA_FILA     OPERACAO VARCHAR2(50) A operação que esta requisição deve fazer.            OPERACIONAL                        —
PCWINTHOR_MYFROTA_FILA        DADOS         CLOB                    Os dados da requisição.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*