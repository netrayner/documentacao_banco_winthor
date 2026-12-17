# 📊 Tabela: PCDOCFISCALHISTPROC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAPROCESSAMENTO | DATE | Data em que o lote de notas foi processado. | OPERACIONAL | — |
| IPSERVIDOR | VARCHAR2(100) | Endereço IP da máquina física ou virtual do cliente onde o serviço está rodando. | OPERACIONAL | — |
| VERSAODOCFISCAL | VARCHAR2(30) | Versão exata do executável/aplicação DOCFISCAL que processou as notas. | OPERACIONAL | — |
| QTDTHREADS | NUMBER(10,0) | Número de threads configuradas no cliente para o processamento paralelo das notas. | OPERACIONAL | — |
| QTDNOTAS | NUMBER(10,0) | Volume absoluto de notas fiscais processadas naquele dia. | OPERACIONAL | — |
| TEMPOMEDIOSEG | NUMBER(10,2) | Média do tempo total de processamento (desde o início da geração até o retorno da SEFAZ) por nota. | OPERACIONAL | — |
| MEMORIARAM | VARCHAR2(60) | Quantidade de memoria da maquina do docfiscal | OPERACIONAL | — |
| CPU | VARCHAR2(60) | CPU da maquina do docfiscal | OPERACIONAL | — |
| VERSAOJRE | VARCHAR2(60) | Versão da JRE | OPERACIONAL | — |
| CODIGO | NUMBER(10,0) | Codigo identificador do registro (PK) | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
