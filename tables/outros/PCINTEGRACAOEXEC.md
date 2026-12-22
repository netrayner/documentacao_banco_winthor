# 📊 Tabela: PCINTEGRACAOEXEC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAACAO | TIMESTAMP(6) | Data em que a ação foi executada | OPERACIONAL | — |
| INTEGRACAO | VARCHAR2(255) | Integração que realizou a ação | OPERACIONAL | — |
| VERSAO | VARCHAR2(80) | Versão da Integração | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(255) | Descrição da operação realizada | OPERACIONAL | — |
| STATUS | VARCHAR2(20) | Status de execução da operação | OPERACIONAL | — |
| PAYLOAD | CLOB | Payload da Integração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
