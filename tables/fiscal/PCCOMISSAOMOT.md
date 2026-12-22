# 📊 Tabela: PCCOMISSAOMOT

> **Descrição (Oracle):** Tabela com as faixas de valores para cálculo de comissão para motoristas, freteiros e ajudantes. As faixas informadas poderão ser por Valor ou Peso do carregamento.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFAIXA | NUMBER(8,0) | Número sequencial gerado automaticamente para identificar unicamente as faixas. \|Campo do tipo numérico, de tamanho 8, sem casas decimais, obrigatória. | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(2) | Identifica se a faixa será por Valor ou Peso do carregamento. \|Campo do tipo caracter, de tamanho 2. | OPERACIONAL | — |
| FAIXAINICIAL | NUMBER(18,6) | Faixa inicial para indicar qual o percentual será usadono cálculo da comissão do motorista, freteiro ou ajudante. \|Campo do tipo numérico, de tamanho 18, com 6 casas decimais. | OPERACIONAL | — |
| FAIXAFINAL | NUMBER(18,6) | Faixa final para indicar qual o percentual será usadono cálculo da comissão do motorista, freteiro ou ajudante. \|Campo do tipo numérico, de tamanho 18, com 6 casas decimais. | OPERACIONAL | — |
| PERCMOT | NUMBER(6,2) | Percentual de comissão, por faixa, a ser aplicado  no cálculo da comissão para o motorista. \|Campo do tipo numérico, de tamanho 6, com 2 casas decimais. | OPERACIONAL | — |
| PERCTERC | NUMBER(6,2) | Percentual de comissão, por faixa, a ser aplicado  no cálculo da comissão para o motorista freteiro. \|Campo do tipo numérico, de tamanho 6, com 2 casas decimais. | OPERACIONAL | — |
| PERCAJUD | NUMBER(6,2) | Percentual de comissão, por faixa, a ser aplicado  no cálculo da comissão para o ajudante. \|Campo do tipo numérico, de tamanho 6, com 2 casas decimais. | OPERACIONAL | — |
| PERMOTTRANSBORDO | NUMBER(8,2) | Indica o percentual comissão motorista transbordo. | OPERACIONAL | — |
| PERAJUDTRANSBORDO | NUMBER(8,2) | Indica o percentual comissão motorista ajudante. | OPERACIONAL | — |
| PERCAJUD2 | NUMBER(6,2) | Percentual de comissão do ajudante 2 | OPERACIONAL | — |
| PERCAJUD3 | NUMBER(6,2) | Percentual de comissão do ajudante 3 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
