# 📊 Tabela: PCFILIALECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Indentifcador de registro | CHAVE PRIMÁRIA (PK) | — |
| TOKEN | VARCHAR2(500) | Token | OPERACIONAL | — |
| LINKLOJA | VARCHAR2(150) | Link da loja | OPERACIONAL | — |
| ATIVO | NUMBER(1,0) | Informa se está ativo | OPERACIONAL | — |
| USAMULTIESTOQUE | NUMBER(1,0) | Define se filial usa processo de multi estoque | OPERACIONAL | — |
| USAMULTIREMESSA | NUMBER(1,0) | Define se filial usa processo de multi remessa | OPERACIONAL | — |
| CONVERTERESTOQUEKIT | NUMBER(1,0) | Flag para determinar conversão do estoque | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
