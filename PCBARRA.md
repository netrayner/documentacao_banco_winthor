# 📊 Tabela: PCBARRA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código produto | CHAVE PRIMÁRIA (PK) | — |
| CODBARRA | NUMBER(20,0) | Código de barras — Indica qual é o código de barras do produto na unidade de venda. | CHAVE PRIMÁRIA (PK) | — |
| DTULTALT | DATE | Dt.Ult.Alteração | OPERACIONAL | — |
| CODFUNCALT | NUMBER(8,0) | Cód.Func.Alteração | OPERACIONAL | — |
| DTCADASTRO | DATE | Dt.Cadastro | OPERACIONAL | — |
| CODFUNCCAD | NUMBER(8,0) | Cód.Func.Cadastro | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Dt.Exclusão | OPERACIONAL | — |
| CODFUNCEXCLUSAO | NUMBER(8,0) | Cód.Func.Exclusão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
