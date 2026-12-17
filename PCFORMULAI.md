# 📊 Tabela: PCFORMULAI

> **Descrição (Oracle):** Tabela com as rotinas e controles que utilizarão as fórmulas do WinThor.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORMULA | NUMBER(10,0) | Campo para identificar a fórmula a ser utilizada. \|Campo do tipo numérico, de tamanho 10, sem casas decimais. | CHAVE PRIMÁRIA (PK) | — |
| CODROTINA | NUMBER(6,0) | Campo para identificar qual rotina utiliza a fórmula. \|Campo do tipo numérico, de tamanho 6, sem casas decimais. | CHAVE PRIMÁRIA (PK) | — |
| CODCONTROLE | NUMBER(6,0) | Campo para identificar qual controle, pertencente a rotina, utiliza a fórmula. \|Campo do tipo numérico, de tamanho 6, sem casas decimais. | CHAVE PRIMÁRIA (PK) | — |
| SITUACAO | VARCHAR2(1) | Indica se o registro está "A - Ativo" ou "I - Inativo".  \|Campo do tipo caracter, de tamanho 32. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
