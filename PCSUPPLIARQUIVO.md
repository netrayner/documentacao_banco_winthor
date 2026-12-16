# 📊 Tabela: PCSUPPLIARQUIVO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | Chave única da tabela | CHAVE PRIMÁRIA (PK) | — |
| CODIGOCLIENTE | NUMBER(22,0) | Código do cliente no winthor | OPERACIONAL | — |
| CODIGOSTATUS | VARCHAR2(25) | Código do status do arquivo obtido no arquivo de retorno UPRET | OPERACIONAL | — |
| ARQUIVO | VARCHAR2(255) | Nome do arquivo | OPERACIONAL | — |
| TIPOARQUIVO | VARCHAR2(10) | Tipo do arquivo, para identificar se é remessa ou retorno | OPERACIONAL | — |
| TIPOSOLICITACAO | VARCHAR2(10) | Tipo da informação podendo ser: 01 - Compra 02 - Prorrogação de Vencimento 03 ¿ Cancelamento Total de Compra  04 ¿ Retorno de Cadastro de Cliente e Alteração de Limite 06 ¿ Alteração de Dados Cadastrais 10 ¿ Cancelamento Parcial de Compra 11 ¿ Bonificação 24-Pagamento de boleto de transação rejeitada | OPERACIONAL | — |
| DTHORAENVIO | TIMESTAMP(6) | Data e hora em que o arquivo foi enviado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
