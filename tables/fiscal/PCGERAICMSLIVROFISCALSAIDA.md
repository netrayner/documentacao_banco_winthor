# 📊 Tabela: PCGERAICMSLIVROFISCALSAIDA

> **Descrição (Oracle):** Tabela de configuração de ICMS para livro fiscal - Operações de venda

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | CÓDIGO DO PRODUTO | CHAVE PRIMÁRIA (PK) | [PCPRODUT](../core/PCPRODUT.md) |
| CODFILIAL | VARCHAR2(2) | CÓDIGO DA FILIAL | CHAVE PRIMÁRIA (PK) | [PCFILIAL](../core/PCFILIAL.md) |
| CONDVENDA | NUMBER(5,0) | CONDIÇÃO DE PAGAMENTO | CHAVE PRIMÁRIA (PK) | — |
| GERAICMSLIVROFISCAL | VARCHAR2(1) | DEVE GERAR ICMS LIVRO FISCAL | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
