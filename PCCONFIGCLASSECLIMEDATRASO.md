# 📊 Tabela: PCCONFIGCLASSECLIMEDATRASO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONFIG | NUMBER(2,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| FAIXAINICIAL | NUMBER(6,0) | Faixa inicial da configuração de classe atraso | CHAVE PRIMÁRIA (PK) | — |
| FAIXAFINAL | NUMBER(6,0) | Faixa final da configuração de classe atraso | CHAVE PRIMÁRIA (PK) | — |
| TIPOJUROS | VARCHAR2(1) | Tipo de juros da configuração de classe atraso | CHAVE PRIMÁRIA (PK) | — |
| PONTOS | NUMBER(6,0) | Pontuação da configuração de classe atraso | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
