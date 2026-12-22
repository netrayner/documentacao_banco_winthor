# 📊 Tabela: PCRECEBIMENTOFV

> **Descrição (Oracle):** Armazena cortes feitos em pedidos do Força de Vendas

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDRCA | NUMBER(10,0) | Numero do pedido do palm | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Codigo do RCA do pedido | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numtranvenda gerado pelo faturamento | OPERACIONAL | — |
| NUMRECEBIMENTO | NUMBER(2,0) | Numero do recebimento | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Parcela do recebimento | CHAVE PRIMÁRIA (PK) | — |
| DUPLIC | NUMBER(10,0) | Numero da nota do pedido | OPERACIONAL | — |
| VALOR | NUMBER(10,2) | Valor do recebimento | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Codigo de cobrança do recebimento | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da Filial | OPERACIONAL | — |
| NUMBANCO | NUMBER(4,0) | Numero do banco | OPERACIONAL | — |
| NUMAGENCIA | NUMBER(4,0) | Numero da agencia | OPERACIONAL | — |
| NUMCHEQUE | NUMBER(8,0) | Numero do Cheque | OPERACIONAL | — |
| OBS | VARCHAR2(20) | observação | OPERACIONAL | — |
| OBS2 | VARCHAR2(60) | Observação 2 | OPERACIONAL | — |
| CODFUNCINC | NUMBER(8,0) | Codigo do Funcionario que incluiu o recebimento | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Codigo do banco | OPERACIONAL | — |
| NUMCONTACORRENTE | NUMBER(10,0) | Numero da conta corrente | OPERACIONAL | — |
| CGCCPFCH | VARCHAR2(18) | Cgc/Cpf do emitente do cheque | OPERACIONAL | — |
| DVAGENCIA | NUMBER(1,0) | Digito verificador da agencia | OPERACIONAL | — |
| DVCHEQUE | NUMBER(1,0) | Digito verificador do cheque | OPERACIONAL | — |
| DVCONTA | NUMBER(1,0) | Digito verificador da conta | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclsuao do recebimento | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de emissao do recebimento | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento do recebimento | OPERACIONAL | — |
| NOSSONUMBANCO | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| CODBARRA | VARCHAR2(44) | Codigo de barras | OPERACIONAL | — |
| LINHADIG | VARCHAR2(65) | Sem descrição | OPERACIONAL | — |
| VERIFICADO | NUMBER(1,0) | Controle de validação | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Observação da importação | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Nùmero do Carregamento | OPERACIONAL | — |
| COMPENSACAOBCO | NUMBER(3,0) | Banco Compensão do cheque | OPERACIONAL | — |
| TXPERM | NUMBER(10,2) | Sentido reversoJUROS RECEBIDOS PELO RCA | OPERACIONAL | — |
| CANCELADO | VARCHAR2(1) | INDICA SE O DESDOBRAMENTO FOI OU NÃO CANCELADO PELO RCA (S=SIM, N=NAO) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
