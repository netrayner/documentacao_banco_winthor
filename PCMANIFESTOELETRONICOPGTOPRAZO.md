# 📊 Tabela: PCMANIFESTOELETRONICOPGTOPRAZO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSEQPRAZO | NUMBER(10,0) | Número sequencial do prazo | CHAVE PRIMÁRIA (PK) | — |
| NUMEVENTO | NUMBER(10,0) | Número sequencial do evento (vinculo com evento) | CHAVE PRIMÁRIA (PK) | — |
| NUMPARCELA | VARCHAR2(3) | Número da parcela | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento da Parcela | OPERACIONAL | — |
| VALORPARCELA | NUMBER(18,6) | Valor da parcela | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Transação do MDF-e | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
