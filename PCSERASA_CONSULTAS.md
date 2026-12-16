# 📊 Tabela: PCSERASA_CONSULTAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Código interno da consulta | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(20) | Tipo do serviço | OPERACIONAL | — |
| DATA | DATE | Data/Hora da importação | OPERACIONAL | — |
| TIPOFJ | VARCHAR2(1) | Pessoa Física ou Jurídica | OPERACIONAL | — |
| DOCPESQ | VARCHAR2(15) | CPF ou CNPJ | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
