# 📊 Tabela: PCPARAMFILIALTRANSF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOFILIALORIGEM | VARCHAR2(2) | Código da Filial Origem Transferência | CHAVE PRIMÁRIA (PK) | — |
| CODIGOFILIALDESTINO | VARCHAR2(2) | Código da Filial Destino Transferência | CHAVE PRIMÁRIA (PK) | — |
| CONFIGURACAO | VARCHAR2(100) | Nome da Configuração | CHAVE PRIMÁRIA (PK) | — |
| VALOR | VARCHAR2(100) | Valor da Configuração | OPERACIONAL | — |
| CODIGO | NUMBER(22,0) | Código Sequencial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
