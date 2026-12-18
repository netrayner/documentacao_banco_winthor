# 📊 Tabela: PCPECA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPECA | NUMBER(10,0) | Código da Peça | CHAVE PRIMÁRIA (PK) | — |
| REGISTROPECA | VARCHAR2(15) | Registro Peça — Será possivel pesquisar a peçao pelo registro peça na pesquisa de peças da aba "Catalogo de Peças" na rotina 316. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Descrição da Peça | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor | OPERACIONAL | — |
| CODEPTO | NUMBER(10,0) | Código do Departamento | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da Seção | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(6,0) | Código da Categoria | OPERACIONAL | — |
| CODSUBCATEGORIA | NUMBER(6,0) | Código da Sub-Categoria | OPERACIONAL | — |
| CODMARCA | NUMBER(8,0) | Código da Marca | OPERACIONAL | — |
| REGISTROPECANOVO | VARCHAR2(15) | Registro Peça Novo — Novo Registro da Peça | OPERACIONAL | — |
| PRECOORCAMENTO | NUMBER(24,6) | Preço de Orçamento da Peça | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código Produto | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Define se a peça está ativa(A) ou Inativa(I) | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de Exclusão da Peça | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
