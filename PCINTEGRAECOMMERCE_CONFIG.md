# 📊 Tabela: PCINTEGRAECOMMERCE_CONFIG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(20,0) | Código da configuração de layout de integração | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição da configuração | OPERACIONAL | — |
| CODLAYOUT | NUMBER(6,0) | Código do layout referente a tabela PCINTEGRAECOMMERCE_LAYOUTC | CHAVE ESTRANGEIRA (FK) | [PCINTEGRAECOMMERCE_LAYOUTC](PCINTEGRAECOMMERCE_LAYOUTC.md) |
| DTEXCLUSAO | DATE | Data da exclusão (inativação) do cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
