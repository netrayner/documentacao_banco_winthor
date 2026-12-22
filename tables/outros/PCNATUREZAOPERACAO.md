# 📊 Tabela: PCNATUREZAOPERACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFISCAL | NUMBER(8,0) | CFOP - Código Fiscal de Operações e de Prestações das Entradas de Mercadorias e Bens e da Aquisição de Serviços | CHAVE PRIMÁRIA (PK) | — |
| CODOPER | VARCHAR2(2) | Código da Operação movimentação de estoque | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Nome da natureza da operação (NOP) | OPERACIONAL | — |
| CODROTINAORIGEM | NUMBER(4,0) | Código da Rotina emissora do documento | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do Cadastro | OPERACIONAL | — |
| DTEXCLUSAO | DATE | DATA DE EXCLUSÃO DO LANÇAMENTO. UTILIZADA PARA IDENTIFICAR LANÇAMENTO INATIVOS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
