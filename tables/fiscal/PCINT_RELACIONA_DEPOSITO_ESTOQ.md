# 📊 Tabela: PCINT_RELACIONA_DEPOSITO_ESTOQ

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGODEPOSITOWMS | NUMBER(10,0) | Código deposito WMS | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAODEPOSITOWMS | VARCHAR2(100) | Descrição deposito WMS | OPERACIONAL | — |
| TIPOESTOQUEERP | VARCHAR2(1) | Tipo estoque ERP | OPERACIONAL | — |
| CODIGODEPOSITOERP | VARCHAR2(50) | Código Deposito ERP | OPERACIONAL | — |
| PADRAOENTRADA | VARCHAR2(1) | Padrão Entrada | OPERACIONAL | — |
| PADRAOSAIDA | VARCHAR2(1) | Padrão Saída | OPERACIONAL | — |
| PADRAOCROSSDOCKENTRADA | VARCHAR2(1) | Padrão Crossdock entrada | OPERACIONAL | — |
| PADRAOCROSSDOCKSAIDA | VARCHAR2(1) | Padrão Crossdock Saída | OPERACIONAL | — |
| PADRAOAVARIASAIDA | VARCHAR2(1) | Padrão Avaria Saída | OPERACIONAL | — |
| PADRAOENTRADADEVOLAVARIA | VARCHAR2(1) | Padrão Entrada Devol Avaria | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
