# 📊 Tabela: PCUNIDADE

> **Descrição (Oracle):** Tabela de cadastro de unidades (PCUNIDADES).

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| UNIDADE | VARCHAR2(6) | Indica a sigla da unidade.\|Campo do tipo caracter, de tamanho 2, obrigatório. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Indica a descrição da unidade.\|Campo do tipo caracter, de tamanho 60. | OPERACIONAL | — |
| UNIDADECTE | VARCHAR2(2) | Unidade do CTE | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data exclusão produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
