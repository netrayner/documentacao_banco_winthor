# 📊 Tabela: PCDEVAVULSO

> **Descrição (Oracle):** Tabela de relac das NFs devolvidas avulsas(PCDEVAVULSO)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Indica o número da transação de saída. | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Indica o número da transação de entrada. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Indica o número da nota fiscal. | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Indica a serie da nota fiscal. | OPERACIONAL | — |
| DTEMISSAO | DATE | Indica a data de emissão da nota fiscal. | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(45) | Chave NFe da nota fiscal de entrada | OPERACIONAL | — |
| MODELO | VARCHAR2(2) | Modelo da NF de entrada | OPERACIONAL | — |
| CODPAIS | NUMBER(6,0) | Código de identificação do país | OPERACIONAL | — |
| CNPJCPFFORNEC | VARCHAR2(18) | CNPJ ou CPF fornecedor | OPERACIONAL | — |
| INSCESTADUAL | VARCHAR2(14) | Inscrição Estadual do fornecedor | OPERACIONAL | — |
| CODMUN | VARCHAR2(7) | Código do município conforme a tabela IBGE | OPERACIONAL | — |
| INSCSUFRAMA | VARCHAR2(9) | Número de inscrição do fornecedor na SUFRAMA | OPERACIONAL | — |
| ENDERECOFORNEC | VARCHAR2(60) | Logradouro e endereço do imóvel | OPERACIONAL | — |
| NUMIMOVELFORNEC | VARCHAR2(10) | Número do imóvel | OPERACIONAL | — |
| COMPLENDFORNEC | VARCHAR2(60) | Dados complementares do endereço | OPERACIONAL | — |
| BAIRROFORNEC | VARCHAR2(60) | Bairro em que o imóvel está situado | OPERACIONAL | — |
| NOMEFORNEC | VARCHAR2(100) | Nome pessoal ou empresarial do fornecedor | OPERACIONAL | — |
| CODFORNEC | VARCHAR2(6) | Código de identificação do fornecedor | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
