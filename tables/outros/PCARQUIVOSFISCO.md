# 📊 Tabela: PCARQUIVOSFISCO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data da geração do arquivo | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa | OPERACIONAL | — |
| PENDENTE | CHAR(1) | Indica se esta pendente de transmissão ou não | OPERACIONAL | — |
| TIPOARQUIVO | CHAR(1) | Indica se é redução ou estoque | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Número de série do ECF | OPERACIONAL | — |
| NUMSERIEPLACAMAE | VARCHAR2(50) | Número de série da placa mãe do PDV | OPERACIONAL | — |
| ARQUIVOXML | CLOB | Conteúdo do XML | OPERACIONAL | — |
| DTINICIAL | DATE | Data de início para estoque | OPERACIONAL | — |
| DTFINAL | DATE | Data final para estoque | OPERACIONAL | — |
| RECIBO | VARCHAR2(200) | Recibo recebido da SEFAZ | OPERACIONAL | — |
| ARQUIVORESPOSTAXML | VARCHAR2(4000) | XML de retorno da SEFAZ | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| STATUSTRANSMISSAO | NUMBER(1,0) | Status de transmição arquivos | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
