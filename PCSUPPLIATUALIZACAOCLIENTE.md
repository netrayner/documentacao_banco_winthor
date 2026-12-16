# 📊 Tabela: PCSUPPLIATUALIZACAOCLIENTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ATRASODIAS | NUMBER(8,0) | Dias de atraso | OPERACIONAL | — |
| CNPJCPF | VARCHAR2(14) | CNPJ/CPF do cliente | OPERACIONAL | — |
| CODIGOEMPRESA | VARCHAR2(2) | Código da empresa do cliente | OPERACIONAL | — |
| CODIGOLOJA | VARCHAR2(4) | Código da loja do cliente | OPERACIONAL | — |
| ID | NUMBER(8,0) | Chave da tabela | CHAVE PRIMÁRIA (PK) | — |
| INDICADORCLIENTENOVO | VARCHAR2(5) | Cliente é novo? | OPERACIONAL | — |
| LIMITECOMPRADISPONIVEL | NUMBER(12,2) | Limite de compra disponível do cliente | OPERACIONAL | — |
| LIMITECOMPRATOTAL | NUMBER(12,2) | Limite de compra total do cliente | OPERACIONAL | — |
| NUMEROCARTAO | VARCHAR2(14) | Número do cartão do cliente | OPERACIONAL | — |
| RAZAOSOCIAL | VARCHAR2(40) | Razão social da empresa | OPERACIONAL | — |
| SALDODMAISCRED | NUMBER(12,2) | Saldo do cartão D+Cred | OPERACIONAL | — |
| STATUS | VARCHAR2(30) | Status do cartão D+Cred | OPERACIONAL | — |
| TAXAIOF | NUMBER(6,3) | Taxa de IOF. Utilizado somente quando o Parceiro efetuar a impressão do boleto junto com a Nota Fiscal | OPERACIONAL | — |
| TAXAMULTA | NUMBER(6,3) | Taxa de multa. Utilizado somente quando o Parceiro efetuar a impressão do boleto junto com a Nota Fiscal | OPERACIONAL | — |
| TAXAPERMANENCIA | NUMBER(6,3) | Taxa de permanência. Utilizado somente quando o Parceiro efetuar a impressão do boleto junto com a Nota Fiscal | OPERACIONAL | — |
| DATARETORNO | DATE | Data de retorno da leitura do arquivo CLI | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
