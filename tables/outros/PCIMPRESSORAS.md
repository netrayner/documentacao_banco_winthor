# 📊 Tabela: PCIMPRESSORAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIMP | NUMBER(10,0) | Código da Impressora | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Descição da Impressora | OPERACIONAL | — |
| IMPRESSORA | VARCHAR2(60) | Caminho Impressora na Rede | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo Filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| SERVIMP | NUMBER(10,0) | Código do Servidor de impressão | OPERACIONAL | — |
| CODIMPSERVIMP | NUMBER(10,0) | Código do Servidor de impressão | OPERACIONAL | — |
| IMPRESSORAATIVA | VARCHAR2(1) | Define se a impressora está ativa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
