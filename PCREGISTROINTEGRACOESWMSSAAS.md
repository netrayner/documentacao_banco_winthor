# 📊 Tabela: PCREGISTROINTEGRACOESWMSSAAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data de integração | OPERACIONAL | — |
| NUMERODOCUMENTO | NUMBER(15,0) | Numero do documento | OPERACIONAL | — |
| TIPO | VARCHAR2(40) | Tipo de Documento | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial no Winthor | OPERACIONAL | — |
| CODFILIALWMSSAAS | VARCHAR2(2) | Código da filial destino no WMS Saas | OPERACIONAL | — |
| API | VARCHAR2(300) | Descrição da api utilizada nesse processo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
