# 📊 Tabela: PCEXCTABESCRSPED

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQUENCIA | NUMBER(10,0) | Vínculo com a tabela PCTABESCRSPED | CHAVE ESTRANGEIRA (FK) | [PCTABESCRSPED](PCTABESCRSPED.md) |
| NCM | VARCHAR2(20) | NCM - Nomenclatura Comum do Mercosul | OPERACIONAL | — |
| CODEXTIPI | VARCHAR2(3) | Código EX TIPI | OPERACIONAL | — |
| VALOR | VARCHAR2(20) | Valor para ser usado em outros tipos de exceções | OPERACIONAL | — |
| TIPOEXCESSAO | VARCHAR2(5) | Tipo de excessão 1 Excessão por NCM e TIPI | OPERACIONAL | — |
| PRIORIDADE | NUMBER(10,0) | Prioridade de verificação da excessão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
