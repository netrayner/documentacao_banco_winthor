# 📊 Tabela: PCMANIFESTOELETRONICOI

> **Descrição (Oracle):** Tabela de Itens do manifesto eletronico

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMMDFE | NUMBER(10,0) | NUMERO DO MANIFESTO | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | NUMERO TRANSACAO DA NOTA/CT | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | NUMERO DE TRANSAÇÃO DO MANIFESTO | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da Nota. | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(44) | Chave da nota fiscal eletrônica transportada no MDFe. | OPERACIONAL | — |
| DTSAIDA | DATE | Data saida | OPERACIONAL | — |
| VLTOTAL | NUMBER(12,2) | Valor total do documento | OPERACIONAL | — |
| SULFRAMA | VARCHAR2(15) | PIN SUFRAMA | OPERACIONAL | — |
| CODIBGE | NUMBER(10,0) | Código IBGE | OPERACIONAL | — |
| ESPECIE | VARCHAR2(2) | Especie do documento | OPERACIONAL | — |
| TIPO | NUMBER(2,0) | 1 - NFe, 2 - NF, 3 - CTe, 4 - CT | OPERACIONAL | — |
| TOTPESO | NUMBER(18,6) | Peso total do documento | OPERACIONAL | — |
| NOMESEGURADORA | VARCHAR2(30) | Nome da Seguradora | OPERACIONAL | — |
| CNPJSEGURADORA | VARCHAR2(14) | Número do CNPJ da seguradora | OPERACIONAL | — |
| NUMAPOLICE | VARCHAR2(20) | Número da Apólice | OPERACIONAL | — |
| NUMAVERBACAO | VARCHAR2(40) | Número da Averbação | OPERACIONAL | — |
| RESPONSAVELSEGURO | NUMBER(1,0) | Responsável pelo seguro | OPERACIONAL | — |
| CNPJRESPSEGURO | VARCHAR2(14) | CNPJ do responsável pelo seguro | OPERACIONAL | — |
| CODCIDADEDESCARREGAMENTO | NUMBER(10,0) | Código cidade descarregamento | OPERACIONAL | — |
| NUMSEQ | NUMBER(8,0) | Numero de sequencia do evento de inclusão do MDFe | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
