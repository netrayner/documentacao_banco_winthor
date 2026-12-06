# 📊 Tabela: PCEQUIPAMENTOINTEGRACAOCLI

### Estrutura de Colunas e Restrições

                    Tabela         Coluna Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEQUIPAMENTOINTEGRACAOCLI CODEQUIPAMENTO  VARCHAR2(4)                 Código do equipamento    CHAVE PRIMÁRIA (PK)                        —
PCEQUIPAMENTOINTEGRACAOCLI         CODCLI  NUMBER(6,0)                     Código do cliente    CHAVE PRIMÁRIA (PK)                        —
PCEQUIPAMENTOINTEGRACAOCLI             QT  NUMBER(4,0) Quantidade de equipamento por cliente            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*