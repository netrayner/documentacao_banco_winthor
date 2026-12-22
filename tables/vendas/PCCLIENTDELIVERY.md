# 📊 Tabela: PCCLIENTDELIVERY

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLIDELIVERY | NUMBER(6,0) | Código do cliente | CHAVE PRIMÁRIA (PK) | — |
| CLIENTE | VARCHAR2(60) | Nome do cliente | OPERACIONAL | — |
| CGCENT | VARCHAR2(18) | CPF/CNPJ | OPERACIONAL | — |
| ENDERENT | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| NUMEROENT | VARCHAR2(6) | Número do endereço | OPERACIONAL | — |
| BAIRROENT | VARCHAR2(40) | Bairro | OPERACIONAL | — |
| TELENT | VARCHAR2(15) | Telefone | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Código cidade | OPERACIONAL | — |
| MUNICENT | VARCHAR2(15) | Municipio | OPERACIONAL | — |
| ESTENT | VARCHAR2(2) | Estado | OPERACIONAL | — |
| CEPENT | VARCHAR2(9) | CEP | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | E-mail | OPERACIONAL | — |
| RG | VARCHAR2(20) | Número da identidade | OPERACIONAL | — |
| IEENT | VARCHAR2(15) | Inscrição estadual | OPERACIONAL | — |
| OBS | VARCHAR2(100) | Observação de cadastro | OPERACIONAL | — |
| DTNASC | DATE | Data de nascimento | OPERACIONAL | — |
| NOMECONTATO | VARCHAR2(40) | Nome do contato do cliente | OPERACIONAL | — |
| TELEFONECONTATO | VARCHAR2(15) | Telefone do contato | OPERACIONAL | — |
| OBSCONTATO | VARCHAR2(75) | Observação do contato | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Dta de exportação para servidor intermediário | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Exportado para o servidor intermediário | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Importado para servidor principal | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Dta de exportação para servidor principal | OPERACIONAL | — |
| IDENTIFICACAO_ESTRANGEIRO | VARCHAR2(20) | Identificação para cliente estrangeiro | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
