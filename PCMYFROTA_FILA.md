# 📊 Tabela: PCMYFROTA_FILA

### Estrutura de Colunas e Restrições

        Tabela       Coluna Tipo/Tamanho       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMYFROTA_FILA DATAINCLFILA TIMESTAMP(6) Data de inclusão na fila.            OPERACIONAL                        —
PCMYFROTA_FILA        CHAVE          RAW   Chave de identificação.            OPERACIONAL                        —
PCMYFROTA_FILA     OPERACAO VARCHAR2(50)       Operação realizada.            OPERACIONAL                        —
PCMYFROTA_FILA        DADOS         CLOB        Valores alterados.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*