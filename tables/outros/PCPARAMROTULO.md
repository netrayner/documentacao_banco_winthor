# 📊 Tabela: PCPARAMROTULO

> **Descrição (Oracle):** Tabela de parâmetro rótulo.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | VARCHAR2(40) | Identificador do rótulo. | CHAVE PRIMÁRIA (PK) | — |
| NOMEEDITOR | VARCHAR2(30) | Como o rótulo será apresentado: RADIOBUTTON, COMBOBOX ou CHECKBOX. | OPERACIONAL | — |
| VALORDEFAULT | VARCHAR2(15) | Valor padrão se o usuário não selecionar nenhum dos valores do rótulo. | OPERACIONAL | — |
| VALORCHECKED | VARCHAR2(15) | Se o NOMEEDITOR for "CHECKBOX", qual valor do rótulo será o Checked. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
