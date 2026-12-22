# 📊 Tabela: PCREQUISICAOAPI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SISTEMA | VARCHAR2(100) | Sistema que recebeu a requisição | OPERACIONAL | — |
| HOSTNAME | VARCHAR2(100) | Nome do servidor em que o sistema está rodando | OPERACIONAL | — |
| DATAINICIAL | DATE | Data da primeira requisição processada | OPERACIONAL | — |
| DATAFINAL | DATE | Data da última requisição processada | OPERACIONAL | — |
| HASH | VARCHAR2(100) | Hash de autenticação | OPERACIONAL | — |
| DADOS | CLOB | Dados processados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
