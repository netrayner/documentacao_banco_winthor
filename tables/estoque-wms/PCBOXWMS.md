# 📊 Tabela: PCBOXWMS

> **Descrição (Oracle):** Tabela de Box WMS (PCBOXWMS)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBOX | NUMBER(4,0) | Codigo do Box | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descricao do Box. | OPERACIONAL | — |
| CODENDERECO | NUMBER(8,0) | Endereco de Stage. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo de filtro para filial disitintas | OPERACIONAL | — |
| DIGITOVERIFICADOR | NUMBER(9,0) | Dígito verificador do box | OPERACIONAL | — |
| CODESTEIRA | NUMBER(6,0) | Código da esteira dentro do Box | OPERACIONAL | — |
| QTPALETE | NUMBER(6,0) | Quantidade de paletes | OPERACIONAL | — |
| PESO | NUMBER(12,6) | CAPACIDADE EM PESO | OPERACIONAL | — |
| VOLUME | NUMBER(12,6) | CAPACIADE EM VOLUME | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
