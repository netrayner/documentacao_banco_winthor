# 📊 Tabela: PCCLIENTCIASHOP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDWEB | NUMBER(10,0) | Número do pedido Ciashop | CHAVE PRIMÁRIA (PK) | — |
| CLIENTE | VARCHAR2(60) | Nome do cliente | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial Winthor | CHAVE PRIMÁRIA (PK) | — |
| CGCENT | VARCHAR2(18) | CPF/CNPJ do cliente | OPERACIONAL | — |
| ENDERENT | VARCHAR2(40) | Endereço do cliente | OPERACIONAL | — |
| NUMEROENT | VARCHAR2(6) | Número do endereço do cliente | OPERACIONAL | — |
| BAIRROENT | VARCHAR2(40) | Bairro do cliente | OPERACIONAL | — |
| TELENT | VARCHAR2(13) | Telefone do cliente | OPERACIONAL | — |
| MUNICENT | VARCHAR2(15) | Município do cliente | OPERACIONAL | — |
| ESTENT | VARCHAR2(2) | UF do cliente | OPERACIONAL | — |
| CEPENT | VARCHAR2(9) | CEP do cliente | OPERACIONAL | — |
| IEENT | VARCHAR2(15) | Inscrição Estadual do cliente | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | Email do cliente | OPERACIONAL | — |
| OBS | VARCHAR2(100) | Observações do cliente | OPERACIONAL | — |
| NOMECONTATO | VARCHAR2(40) | Nome do contato do cliente | OPERACIONAL | — |
| TELEFONECONTATO | VARCHAR2(13) | Telefone do contato do cliente | OPERACIONAL | — |
| OBSCONTATO | VARCHAR2(75) | Observações do contato do cliente | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Código da cidade do cliente | OPERACIONAL | — |
| RG | VARCHAR2(20) | Número do RG do contato do cliente | OPERACIONAL | — |
| DTNASC | DATE | Data de nascimento do contato do cliente | OPERACIONAL | — |
| IDENTIFICACAO_ESTRANGEIRO | VARCHAR2(20) | Número do documento de identificação de contato estrangeiro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
