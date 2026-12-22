# 📊 Tabela: PCEXCECAOUFMEDABCFARMA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODEXCECAO | VARCHAR2(8) | Código da Exceção | CHAVE PRIMÁRIA (PK) | — |
| ALIQCALCPF | NUMBER(8,4) | Alíquota para Cálculo do Preço Fábrica | OPERACIONAL | — |
| DESCRICAORESUMIDA | VARCHAR2(20) | Descrição Resumida | OPERACIONAL | — |
| DESCRICAODETALHADA | VARCHAR2(80) | Descrição Detalhada | OPERACIONAL | — |
| DESATIVADO | VARCHAR2(1) | Desativada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
