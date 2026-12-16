# 📊 Tabela: PCCLIREFFV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IMPORTADO | NUMBER(1,0) | Flag de importação do pedido | OPERACIONAL | — |
| CGCCLI | VARCHAR2(18) | cgc/Cpf do cliente | CHAVE PRIMÁRIA (PK) | — |
| CODREF | NUMBER(2,0) | sequencial para referencia por cliente | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente | OPERACIONAL | — |
| EMPREFER | VARCHAR2(40) | nome da referencia | OPERACIONAL | — |
| TELREFER | VARCHAR2(13) | Telefone da referencia | OPERACIONAL | — |
| CONTATOREFER | VARCHAR2(40) | Contato da referencia | OPERACIONAL | — |
| LIMCREDREFER | NUMBER(14,2) | Limite de credito | OPERACIONAL | — |
| DTCADASTROREFER | DATE | Data de cadastro da referencia | OPERACIONAL | — |
| DTULTCOMPREFER | DATE | Data da ultima compra | OPERACIONAL | — |
| VLULTCOMPREFER | NUMBER(14,2) | Valor da ultima compra | OPERACIONAL | — |
| OBS | VARCHAR2(80) | Observação | OPERACIONAL | — |
| DTMAIORCOMPREFER | DATE | Data da maior compra | OPERACIONAL | — |
| VLMAIORCOMPREFER | NUMBER(14,2) | Valor da maior compra | OPERACIONAL | — |
| CODCOBREFER | VARCHAR2(4) | Codigo de cobrança | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Mensagem de retorno da package | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do registro na tabela | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
