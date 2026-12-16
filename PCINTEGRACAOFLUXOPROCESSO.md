# 📊 Tabela: PCINTEGRACAOFLUXOPROCESSO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDFLUXO | NUMBER(5,0) | Id do fluxo; | OPERACIONAL | — |
| CODIGOPROCESSO | NUMBER(10,0) | Código do processo; | OPERACIONAL | — |
| ID | NUMBER(10,0) | Identificação do registro; | CHAVE PRIMÁRIA (PK) | — |
| INTERVALOSEGUNDOS | NUMBER(10,0) | Intervalo de Tempo (em segundos) entre as Execuções | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(80) | Descrição do Processo em questão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
