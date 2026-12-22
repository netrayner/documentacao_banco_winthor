# 📊 Tabela: PCCONDICAOVENDA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONDICAOVENDA | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| DTVALIDINICIAL | DATE | Data inicial do periódo de vigência da condição de venda | OPERACIONAL | — |
| DTVALIDFINAL | DATE | Data final do periódo de vigência da condição de venda | OPERACIONAL | — |
| TIPODESCBONIF | VARCHAR2(1) | Tipo de desconto para Bonificação | OPERACIONAL | — |
| TIPOVALORMINIMO | VARCHAR2(1) | Tipo de valor mínino para o período | OPERACIONAL | — |
| VALORMINIMOPED | NUMBER(15,2) | Valor mínimo do pedido | OPERACIONAL | — |
| CONDICAOINTEGRAD | VARCHAR2(1) | Condição da integradora | OPERACIONAL | — |
| TIPOPRAZOINTEGRAD | VARCHAR2(1) | Tipo de prazo da integradora | OPERACIONAL | — |
| PRAZOINTEGRAD | NUMBER(3,0) | Prazo da integradora | OPERACIONAL | — |
| CODPRAZOINTEGRAD | VARCHAR2(20) | Código Prazo | OPERACIONAL | — |
| TIPOPLPAG | NUMBER(1,0) | Tipo de Plano de Pagamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
