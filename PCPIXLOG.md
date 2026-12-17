# 📊 Tabela: PCPIXLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| NUMTRANSVENDA | VARCHAR2(12) | Número da transação de venda do título a receber | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Número da prestação do título a receber | OPERACIONAL | — |
| OPERACAO | VARCHAR2(10) | Descrição da operação realizada | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status da operação realizada | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(4000) | Descrição da informação do log | OPERACIONAL | — |
| DATAHORA | TIMESTAMP(6) | Data e hora da log | OPERACIONAL | — |
| ARQUIVOJSON | CLOB | Arquivo em formato JSON do envio e retorno da API para geração do PIX Cobrança | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
