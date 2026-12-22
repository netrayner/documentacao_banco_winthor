# 📊 Tabela: PCREINFR9000

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| GRUPOID | NUMBER(8,0) | Grupo identificador | OPERACIONAL | — |
| MES | NUMBER(8,0) | Mês de referência | OPERACIONAL | — |
| ANO | NUMBER(8,0) | Ano de referência | OPERACIONAL | — |
| EVENTO | VARCHAR2(6) | Evento | OPERACIONAL | — |
| DTSOLICITACAOEXCLUSAO | DATE | Data de solicitação de exclusão | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão | OPERACIONAL | — |
| RECIBO | VARCHAR2(150) | Numero do recibo | OPERACIONAL | — |
| IDREGEVENTO | NUMBER(8,0) | Id do evento períodico | OPERACIONAL | — |
| RECUPERACAO_RECIBO | VARCHAR2(10) | Informaç.ão se o recibo foi obtido por consulta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
