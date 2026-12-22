# 📊 Tabela: PCINT_PRODUTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CGC | VARCHAR2(20) | CNPJ Depositante | OPERACIONAL | — |
| CODREFERENCIA | VARCHAR2(20) | Código de Referência (Código do produto do fornecedor) | OPERACIONAL | — |
| CODIGOINTERNO | VARCHAR2(20) | Código Interno do  Produto | OPERACIONAL | — |
| DESCR | VARCHAR2(80) | Descrição do Produto | OPERACIONAL | — |
| TIPOPROD | VARCHAR2(40) | Tipo de Produto (LIVRO,  Utensílios, Alimento...) | OPERACIONAL | — |
| CNPJFAMILIA | VARCHAR2(20) | Familia (CNPJ da Produtor) | OPERACIONAL | — |
| SUBFAMILIA | VARCHAR2(60) | Subfamilia do Produto | OPERACIONAL | — |
| MARCA | VARCHAR2(60) | Marca do Produto | OPERACIONAL | — |
| SUBMARCA | VARCHAR2(60) | Submarca do Produto | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Produto Ativo | OPERACIONAL | — |
| COR | VARCHAR2(20) | Cor do Produto | OPERACIONAL | — |
| MANUFATURADO | VARCHAR2(1) | Produto Manufaturado | OPERACIONAL | — |
| SAZONAL | VARCHAR2(1) | Produto Sazonal | OPERACIONAL | — |
| SEGREGADO | VARCHAR2(1) | Produto Segregado | OPERACIONAL | — |
| PRAZOVALIDADE | VARCHAR2(10) | Prazo de Validade  em dias | OPERACIONAL | — |
| PRAZOCOMERCIALIZACAO | VARCHAR2(10) | Prazo de Comercialização  em dias | OPERACIONAL | — |
| PRAZOCRITICO | VARCHAR2(10) | Prazo Crítico em dias | OPERACIONAL | — |
| SUBTIPOPROD | VARCHAR2(40) | Subtipo do produto | OPERACIONAL | — |
| PRECADASTRO | VARCHAR2(1) | Cadastro parcial do produto | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Determina se o status da linha de registro, podendo o status definir se houve integração, se houve erro na tentativa de integração ou se está aguardando integração. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação a ser gravada quando a integração resultar em erro. | OPERACIONAL | — |
| PESOBRUTO | NUMBER(12,6) | Peso do bruto do produto | OPERACIONAL | — |
| PESOLIQUIDO | NUMBER(12,6) | Peso líquido do produto | OPERACIONAL | — |
| ALTURA | NUMBER(10,3) | Altura do produto | OPERACIONAL | — |
| LARGURA | NUMBER(10,3) | Largura do produto | OPERACIONAL | — |
| COMPRIMENTO | NUMBER(10,3) | Comprimento do produto | OPERACIONAL | — |
| VOLUME | NUMBER(20,8) | Volume do produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
