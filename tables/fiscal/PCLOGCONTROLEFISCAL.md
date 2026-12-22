# 📊 Tabela: PCLOGCONTROLEFISCAL

> **Descrição (Oracle):** Tabela de Log de Controle das Opções Acessórias

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLOC | NUMBER(9,0) | código do log | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | código de filial | OPERACIONAL | — |
| DATA | DATE | data da execução do recalculo | OPERACIONAL | — |
| OPCAO | VARCHAR2(20) | opção de recalculo - estoque / historico / piscofins | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | código do funcionário | OPERACIONAL | — |
| DTINICIAL | DATE | data incial | OPERACIONAL | — |
| DTFINAL | DATE | data final | OPERACIONAL | — |
| MAQUINA | VARCHAR2(100) | maquina utilizada | OPERACIONAL | — |
| TERMINAL | VARCHAR2(50) | terminal utilizado | OPERACIONAL | — |
| OSUSER | VARCHAR2(30) | usuario do sistema operacional | OPERACIONAL | — |
| CODIGOORIGEM | NUMBER(10,0) | Código Origem | OPERACIONAL | — |
| OBSERVACOES | CLOB | serão gravados todos os produtos que forem recalculados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
