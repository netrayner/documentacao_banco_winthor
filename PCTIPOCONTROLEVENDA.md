# 📊 Tabela: PCTIPOCONTROLEVENDA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTIPOCONTROLEVENDA | NUMBER(3,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(30) | Descrição | OPERACIONAL | — |
| CRITICANUMDOC | VARCHAR2(1) | Critica o Número do Documento | OPERACIONAL | — |
| CRITICADTVALIDADE | VARCHAR2(1) | Critica a Data de Validade | OPERACIONAL | — |
| TIPOVALIDACAO | VARCHAR2(1) | Tipo de Validação (1 - Recusar Item; 2 - Gravar Pedido como Bloqueado) | OPERACIONAL | — |
| DEDUZDEVOLUCOES | VARCHAR2(1) | Deduz Devolução de Itens | OPERACIONAL | — |
| PESOLIMITEMES | NUMBER(16,3) | Peso limite autorizado por mês. | OPERACIONAL | — |
| UTILIZAPESOLIMITEMES | VARCHAR2(1) | Utiliza Peso limite autorizado por mês. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
