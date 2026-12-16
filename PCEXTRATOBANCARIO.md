# 📊 Tabela: PCEXTRATOBANCARIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDLANCAMENTO | NUMBER(20,0) | Chave Primária identifica o registro | CHAVE PRIMÁRIA (PK) | — |
| DATAINTEGRACAO | DATE | Data que buscou os dados na API | OPERACIONAL | — |
| CONCILIADO | VARCHAR2(1) | Já Conciliado | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do banco utilizado para conexão | OPERACIONAL | — |
| DATALANCAMENTO | DATE | Data Lançamento | OPERACIONAL | — |
| NUMERODOCUMENTO | NUMBER(20,0) | Número Documento | OPERACIONAL | — |
| VALORLANCAMENTO | NUMBER(16,2) | Valor Lançamento | OPERACIONAL | — |
| SINALLANCAMENTO | VARCHAR2(1) | Sinal Lançamento | OPERACIONAL | — |
| CODIGOLANCAMENTO | NUMBER(20,0) | Código Lançamento | OPERACIONAL | — |
| HISTORICO | VARCHAR2(500) | Segunda Linha Lançamento | OPERACIONAL | — |
| DESCRITIVOABREVIADO | VARCHAR2(100) | Descritivo Lançamento Abreviado | OPERACIONAL | — |
| DESCRITIVOCOMPLETO | VARCHAR2(500) | Descritivo Lançamento Completo | OPERACIONAL | — |
| NUMTRANS | NUMBER(10,0) | Número de Transação da tabela de lançamento | OPERACIONAL | — |
| IDLANCAMENTOGUID | VARCHAR2(50) | Id do lançamento em formato GUID, gerado pela integração bancária com o Itaú. | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Operação retornada na integração com o Itaú, sendo C para Crédito ou D para Débito. | OPERACIONAL | — |
| CORRELATIONID | VARCHAR2(50) | UUID gerado e enviado ao banco para agrupar itens retornados em pesquisa a API do Itaú. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
