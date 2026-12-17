# 📊 Tabela: PCDFESPROCESSADOS

> **Descrição (Oracle):** Armazena as quantidades de documentos processados por status.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data do processamento | OPERACIONAL | — |
| CHAVEDOCUMENTO | VARCHAR2(44) | Chave do documento | OPERACIONAL | — |
| TIPODOC | VARCHAR2(7) | Tipo do documento, pode ser NFE, CTE, MDFE, CCE | OPERACIONAL | — |
| STATUS | VARCHAR2(100) | Status do documento (CANCELADO, APROVADO, EM_PROCESSAMENTO, REPROVADO_LOCAL, REPROVADO_SEFAZ) | OPERACIONAL | — |
| TIPOEMISSAO | VARCHAR2(1) | Tipo emissão do documento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
