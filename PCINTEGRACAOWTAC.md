# 📊 Tabela: PCINTEGRACAOWTAC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER | Código integração | OPERACIONAL | — |
| SERVICO | VARCHAR2(80) | Serviço Integraçaõ utilizado | OPERACIONAL | — |
| VERSAO | VARCHAR2(80) | Versão Integração | OPERACIONAL | — |
| CODIGOFILA | VARCHAR2(80) | Codigo Fila integracao | OPERACIONAL | — |
| CODIGORETORNOFILA | VARCHAR2(80) | Codigo Retorno Fila Integração | OPERACIONAL | — |
| STATUS | NUMBER | Status Integração | OPERACIONAL | — |
| NOME | VARCHAR2(80) | Nome Integração | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Campo referente se a integração está ativa ou não | OPERACIONAL | — |
| CODIGOINTEGRACAO | NUMBER(4,0) | Identificação do código da integração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
