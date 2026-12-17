# 📊 Tabela: PCLOGSPLITPGTO737

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDLOG | NUMBER(20,0) | Identificador único do registro de log do split de pagamento. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data e hora em que o log foi gravado. | OPERACIONAL | — |
| CODUSUR | NUMBER(8,0) | Código do usuário que executou a operação de desdobramento/agrupamento. | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(8,0) | Número da transação associada à gravação do split. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial onde a operação foi realizada. | OPERACIONAL | — |
| CODFORNEC_ORIGEM | NUMBER(6,0) | Código do fornecedor original do título (antes do split). | OPERACIONAL | — |
| CODFORNEC_DESTINO | NUMBER(6,0) | Código do fornecedor destinatário da parcela gerada no split. | OPERACIONAL | — |
| PERMITESPLIT_DESTINO | VARCHAR2(1) | Valor (S/N) do campo de elegibilidade do fornecedor destino no momento da gravação. | OPERACIONAL | — |
| RECNUM | NUMBER(8,0) | Número do lançamento/título base processado na rotina 737. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
