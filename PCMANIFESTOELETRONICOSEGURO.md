# 📊 Tabela: PCMANIFESTOELETRONICOSEGURO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Transação do MDFe que vinculado a este seguro | OPERACIONAL | — |
| NOMESEGURADORA | VARCHAR2(30) | Nome da seguradora vinculada ao MDFe | OPERACIONAL | — |
| CNPJSEGURADORA | VARCHAR2(14) | CNPJ da segurador vinculada o MDFe | OPERACIONAL | — |
| RESPONSAVELSEGURO | NUMBER(1,0) | 1 - Emitente do MDFe 2 - Contratante do serviço de transporte | OPERACIONAL | — |
| CNPJRESPSEGURO | VARCHAR2(14) | CNPJ do responsável pelo seguro do MDFe | OPERACIONAL | — |
| NUMAVERBACAO | VARCHAR2(40) | Número de averbação do seguro contratado | OPERACIONAL | — |
| NUMAPOLICE | VARCHAR2(20) | Número da apolice do seguro contrato | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
