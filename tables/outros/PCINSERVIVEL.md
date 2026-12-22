# 📊 Tabela: PCINSERVIVEL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODINSERVIVEL | NUMBER(6,0) | Código sequencial identificador de grupo inservível | CHAVE PRIMÁRIA (PK) | — |
| AMPERAGEM | NUMBER(6,0) | Representa a amperagem do inservível | OPERACIONAL | — |
| PESO | NUMBER(12,6) | Peso em KG da carcaça do inservível | OPERACIONAL | — |
| VLVENDA | NUMBER(18,6) | Valor na venda do inservível | OPERACIONAL | — |
| VLCOMPRA | NUMBER(18,6) | Valor na compra do inservível | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data para exclusão lógica | OPERACIONAL | — |
| CODPRODCARCACA | NUMBER(6,0) | Código do produto vinculado à Carcaça, cadastrado na rotina 203. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
