# 📊 Tabela: PCBIONEXOPDCI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID_PDC | NUMBER(10,0) | Identificação do pedido | CHAVE PRIMÁRIA (PK) | — |
| SEQUENCIA | NUMBER(10,0) | Sequência dos itens do pedido | CHAVE PRIMÁRIA (PK) | — |
| ID_ARTIGO | NUMBER(10,0) | Identificação do artigo | OPERACIONAL | — |
| CODIGO_PRODUTO | VARCHAR2(100) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO_PRODUTO | VARCHAR2(100) | Descrição do pedido | OPERACIONAL | — |
| QUANTIDADE | NUMBER(18,6) | Quatidade de itens | OPERACIONAL | — |
| VALOR | NUMBER(18,6) | Valor total do item | OPERACIONAL | — |
| MARCA_FAVORITA | VARCHAR2(100) | Marca do produto | OPERACIONAL | — |
| FABRICANTE | VARCHAR2(300) | Fabricante do produto | OPERACIONAL | — |
| IVA | VARCHAR2(3) | Imposto IVA | OPERACIONAL | — |
| PRECO_UNITARIO_LIQUIDO | NUMBER(12,6) | Preço unitário do item | OPERACIONAL | — |
| ICMS | NUMBER(12,6) | ICMS do produto | OPERACIONAL | — |
| IPI | NUMBER(12,6) | IPI do produto | OPERACIONAL | — |
| COMENTARIO | VARCHAR2(3000) | Comentário para o produto | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| QUANTIDADEATENDIDA | NUMBER(12,6) | Quantidade separada/conferida do produto | OPERACIONAL | — |
| ID_CONFIRMACAO | NUMBER(10,0) | Identificação da confirmação | OPERACIONAL | — |
| MSGULT_ENV | VARCHAR2(4000) | Última mensagem enviava | OPERACIONAL | — |
| ENVIADONACOTACAO | VARCHAR2(1) | Enviado na cotação | OPERACIONAL | — |
| UNIDADE_MEDIDA | VARCHAR2(100) | Unidade de medida | OPERACIONAL | — |
| ID_UNIDADE_MEDIDA | NUMBER(20,6) | Identificação da unidade de medida | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
