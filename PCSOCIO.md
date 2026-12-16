# 📊 Tabela: PCSOCIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSOCIO | NUMBER(5,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NOME_SOCIO | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| CNPJ_CPF_CEI | VARCHAR2(15) | Indica a inscrição do sócio.\|Campo do tipo caracter, de tamanho 15. | OPERACIONAL | — |
| RG | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| ENDERECO | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| BAIRRO | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CEP | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| TELEFONE01 | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| TELEFONE02 | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| CELULAR | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| EMAIL | VARCHAR2(70) | Sem descrição | OPERACIONAL | — |
| REPRESENTANTE | CHAR(1) | Sem descrição | OPERACIONAL | — |
| CARGO | VARCHAR2(30) | Indica o cargo do sócio. | OPERACIONAL | — |
| TIPOINSCRICAO | VARCHAR2(1) | Indica o tipo da inscrição CNPJ, CPF ou CEI. | OPERACIONAL | — |
| FUNCAO | VARCHAR2(4) | Função do sócio. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
