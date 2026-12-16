# 📊 Tabela: PCSYSTAXPRODENVIADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto do Winthor | CHAVE PRIMÁRIA (PK) | — |
| ORIGMERCTRIB | VARCHAR2(1) | Origem da Mercadoria ou Serviço | CHAVE PRIMÁRIA (PK) | — |
| ERRO | VARCHAR2(1) | RETORNO DE ERRO DO SERVIÇO | OPERACIONAL | — |
| MESSAGE | VARCHAR2(200) | MENSAGEM RETORNADA PELO SERVICO SYSTAX | OPERACIONAL | — |
| EXTRA | VARCHAR2(200) | ERROR EXTRA | OPERACIONAL | — |
| DT_ENVIO | DATE | DATA DE ENVIO DOS PRODUTOS A SYSTAX | OPERACIONAL | — |
| DT_INSERT | DATE | DATA DE INSERÇÃO NA TABELA | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
