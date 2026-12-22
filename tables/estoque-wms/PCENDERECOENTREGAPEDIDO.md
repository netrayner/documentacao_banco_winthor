# 📊 Tabela: PCENDERECOENTREGAPEDIDO

> **Descrição (Oracle):** Endereço de entrega do pedido.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Um número único para identificar o pedido. | CHAVE PRIMÁRIA (PK) | — |
| ENDERECO | VARCHAR2(40) | Descrição do endereço de entrega. | OPERACIONAL | — |
| NUMERO | VARCHAR2(6) | Número do endereço de entrega. | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(80) | Complemento do endereço de entrega. | OPERACIONAL | — |
| BAIRRO | VARCHAR2(40) | Bairro do endereço de entrega. | OPERACIONAL | — |
| MUNICIPIO | VARCHAR2(15) | Municipio do endereço de entrega. | OPERACIONAL | — |
| ESTADO | VARCHAR2(2) | Estado do endereço de entrega. | OPERACIONAL | — |
| CEP | VARCHAR2(9) | Cep do endereço de entrega. | OPERACIONAL | — |
| TELEFONE | VARCHAR2(13) | Telefone no local de entrega. | OPERACIONAL | — |
| FAX | VARCHAR2(15) | Fax no local de entrega. | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Número da cidade de entrega. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
