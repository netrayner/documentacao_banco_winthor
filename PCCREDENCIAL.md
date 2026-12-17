# 📊 Tabela: PCCREDENCIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCREDENCIAL | NUMBER(4,0) | Código da credencial | CHAVE PRIMÁRIA (PK) | — |
| CLIENTID | VARCHAR2(200) | CLIENT ID NO BANCO | OPERACIONAL | — |
| CLIENTSECRET | VARCHAR2(200) | CLIENT SECRET NO BANCO | OPERACIONAL | — |
| URITOKEN | VARCHAR2(4000) | URI TOKEN ENVIADO PELO BANCO | OPERACIONAL | — |
| URIENVIOCP | VARCHAR2(1000) | URI ENVIO CONTAS A PAGAR | OPERACIONAL | — |
| URIRETORNOCP | VARCHAR2(1000) | URI RETORNO CONTAS A PAGAR | OPERACIONAL | — |
| UTILIZAAPICP | VARCHAR2(1) | UTILIZA INTEGRAÇÃO POR API PARA O CONTAS A PAGAR (H- HOMOLOGAÇÃO, P- PRODUÇÃO, N - NÃO) | OPERACIONAL | — |
| DIRETORIOCRTFILE | VARCHAR2(1000) | Diretorio do arquivo CRT solicitado no certificado da requisicao | OPERACIONAL | — |
| DIRETORIOKEYFILE | VARCHAR2(1000) | Diretorio do arquivo KEY solicitado no certificado da requisicao | OPERACIONAL | — |
| UTILIZAAPIEB | VARCHAR2(1) | Utiliza Integração por API para Extrato Bancário | OPERACIONAL | — |
| URIEXTRATOBANCARIO | VARCHAR2(1000) | URI Extrato Bancário | OPERACIONAL | — |
| AMBIENTETESTE | VARCHAR2(1) | Caso esteja igual a S a busca pela URL do token será realizada no ambiente Sandbox, caso contrário irá validar o campo UTILIZAAPICP. | OPERACIONAL | — |
| CLIENTIDPIX | VARCHAR2(200) | CLIENT ID ESPECÍFICO PARA PIX NO BRADESCO | OPERACIONAL | — |
| CLIENTSECRETPIX | VARCHAR2(200) | CLIENT SECRET ESPECÍFICO PARA PIX NO BRADESCO | OPERACIONAL | — |
| UTILIZAAPIPIX | VARCHAR2(1) | Utiliza integração por API PIX (H- Homologação, P- Produção, N - Não) | OPERACIONAL | — |
| CLIENTIDEB | VARCHAR2(256) | CLIENT ID Específico para extrato bancário | OPERACIONAL | — |
| CLIENTSECRETEB | VARCHAR2(256) | CLIENT SECRET Específico para extrato bancario | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
