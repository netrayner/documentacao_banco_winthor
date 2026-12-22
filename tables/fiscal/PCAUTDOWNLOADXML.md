# 📊 Tabela: PCAUTDOWNLOADXML

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPO | VARCHAR2(1) | Tipo (E) Entrada ou (S) Saida | OPERACIONAL | — |
| PCAUTDOWNLOADXML_ID | NUMBER(6,0) | Campo Sequencial | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSACAO | NUMBER(10,0) | Numero da transacao saida/entrada | OPERACIONAL | — |
| TIPOPESSOA | VARCHAR2(1) | Tipo de pessoa Física ou Jurídica | OPERACIONAL | — |
| CGC | VARCHAR2(18) | CGC ou CPF de acordo com o TIPOPESSOA | OPERACIONAL | — |
| NOME | VARCHAR2(60) | Nome ou Razão social | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(60) | Descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
