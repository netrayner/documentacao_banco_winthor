# 📊 Tabela: PCDESTSITTRIBUT

> **Descrição (Oracle):** Tabela com a configuração do destino da geração de cada operação das Situações Tributárias.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SITTRIBUT | VARCHAR2(3) | Campo que especifica a situação tributária. \|Campo do tipo caracter, de tamanho 3. | CHAVE PRIMÁRIA (PK) | — |
| VLISENTAS | VARCHAR2(1) | Quando tiver o valor "S", identifica onde deve ser gerado a diferença de redução de  base de  calculo ou outro valor de situação tributária. \|Campo do tipo caracter, de tamanho 1. | OPERACIONAL | — |
| VLOUTRAS | VARCHAR2(1) | Quando tiver o valor "S", identifica onde deve ser gerado a diferença de redução de  base de  calculo ou outro valor de situação tributária. \|Campo do tipo caracter, de tamanho 1. | OPERACIONAL | — |
| VLBASEICMS | VARCHAR2(1) | O valor da base de cálculo do ICMS redizida será destacado na coluna Outras ou Isento do Livro Fiscal | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
