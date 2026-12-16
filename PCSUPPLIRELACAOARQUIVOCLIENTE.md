# 📊 Tabela: PCSUPPLIRELACAOARQUIVOCLIENTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(22,0) | Código do cliente | OPERACIONAL | — |
| ID | NUMBER(22,0) | Chave da tabela | CHAVE PRIMÁRIA (PK) | — |
| IDARQUIVO | NUMBER(22,0) | Chave estrangeira da tabela PCSUPPLIARQUIVO | OPERACIONAL | — |
| IDCLI | NUMBER(22,0) | Chave estrangeira da tabela PCSUPPLIATUALIZACAOCLIENTE | OPERACIONAL | — |
| IDUPRET | NUMBER(22,0) | Chave estrangeira da tabela PCSUPPLIRETSOLICITACAO | OPERACIONAL | — |
| SOLICITACAOENCERRADA | VARCHAR2(1) | Solicitação encerrada? | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
