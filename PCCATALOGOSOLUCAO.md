# 📊 Tabela: PCCATALOGOSOLUCAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(250) | Descrição do catálogo de soluções | OPERACIONAL | — |
| CATALOGOPENDENCIACODIGO | NUMBER(10,0) | Identificador do catálogo de pendência | CHAVE ESTRANGEIRA (FK) | [PCCATALOGOPENDENCIA](PCCATALOGOPENDENCIA.md) |
| EDITAVEL | NUMBER(1,0) | Informa se o catálogo é editável | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
