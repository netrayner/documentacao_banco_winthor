# 📊 Tabela: PCCLIENTBIONEXO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| CLIENTE | VARCHAR2(60) | Descrição do cliente | OPERACIONAL | — |
| FANTASIA | VARCHAR2(40) | Descrição do nome de fantasia do cliente | OPERACIONAL | — |
| CGCENT | VARCHAR2(18) | CPF/CNPJ do cliente | OPERACIONAL | — |
| INSCESTADUAL | VARCHAR2(20) | Inscrição estadual do cliente | OPERACIONAL | — |
| EMAILNFE | VARCHAR2(100) | Email usado para envio do arquivo NFE | OPERACIONAL | — |
| CEPCOM | VARCHAR2(9) | CEP do cliente | OPERACIONAL | — |
| ENDERCOM | VARCHAR2(40) | Endereço comercial do cliente | OPERACIONAL | — |
| MUNICCOM | VARCHAR2(15) | Município do endereço comercial do cliente | OPERACIONAL | — |
| ESTCOM | VARCHAR2(2) | Unidade federativa do endereço comercial do cliente | OPERACIONAL | — |
| TELCOM | VARCHAR2(13) | Telefone comercial do cliente | OPERACIONAL | — |
| FAXCOM | VARCHAR2(15) | Fax comercial do cliente | OPERACIONAL | — |
| CEPENT | VARCHAR2(9) | CEP do endereço comercial do cliente | OPERACIONAL | — |
| ENDERENT | VARCHAR2(40) | Endereço de entrega do cliente | OPERACIONAL | — |
| MUNICENT | VARCHAR2(15) | Município do endereço de entrega do cliente | OPERACIONAL | — |
| ESTENT | VARCHAR2(2) | Unidade federativa do endereço de entrega do cliente | OPERACIONAL | — |
| TELENT | VARCHAR2(13) | Telefone de entrega do cliente | OPERACIONAL | — |
| CEPCOB | VARCHAR2(9) | CEP de cobrança do cliente | OPERACIONAL | — |
| ENDERCOB | VARCHAR2(40) | Endereço de cobrança do cliente | OPERACIONAL | — |
| MUNICCOB | VARCHAR2(15) | Munícipio de cobrança do cliente | OPERACIONAL | — |
| ESTCOB | VARCHAR2(2) | Unidade federativa do endereço de cobrança do cliente | OPERACIONAL | — |
| TELCOB | VARCHAR2(13) | Telefone de cobrança do cliente | OPERACIONAL | — |
| CODPRACA | NUMBER(6,0) | Código da praça vinculada ao cliente | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
