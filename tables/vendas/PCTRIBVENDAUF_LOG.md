# 📊 Tabela: PCTRIBVENDAUF_LOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data da alteração | OPERACIONAL | — |
| CODTRIBVENDAUF | NUMBER(6,0) | Código de tributação de venda por UF | OPERACIONAL | — |
| OPERACAO | VARCHAR2(20) | Tipo de Operação Inclusão, Edição | OPERACIONAL | — |
| CODFUNC | NUMBER(4,0) | Cod.Funcionario alteração | OPERACIONAL | — |
| ROTINA | VARCHAR2(30) | Rotina que realizou alteração | OPERACIONAL | — |
| CODNCMEX_NEW | VARCHAR2(20) | Código NCM mais Ex Novo | OPERACIONAL | — |
| CODNCMEX_OLD | VARCHAR2(20) | Código NCM mais Ex Anterior | OPERACIONAL | — |
| CODFILIAL_NEW | VARCHAR2(2) | Código da filial de origem Novo | OPERACIONAL | — |
| CODFILIAL_OLD | VARCHAR2(2) | Código da filial de origem Anterior | OPERACIONAL | — |
| UFDESTINO_NEW | VARCHAR2(2) | Estado de destino Novo | OPERACIONAL | — |
| UFDESTINO_OLD | VARCHAR2(2) | Estado de destino Anterio | OPERACIONAL | — |
| CODST_NEW | NUMBER(4,0) | Código do ST Novo | OPERACIONAL | — |
| CODST_OLD | NUMBER(4,0) | Código do ST Anterior | OPERACIONAL | — |
| CODTRIBPISCOFINS_NEW | NUMBER(4,0) | Código da tributação do PIS/COFINS Novo | OPERACIONAL | — |
| CODTRIBPISCOFINS_OLD | NUMBER(4,0) | Código da tributação do PIS/COFINS Anterior | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
