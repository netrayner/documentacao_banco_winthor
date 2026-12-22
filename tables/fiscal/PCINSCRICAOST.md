# 📊 Tabela: PCINSCRICAOST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| UF | VARCHAR2(2) | UF a qual pertence a IE da Filial. Rotina 533. IE Subst. Tribut. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Filial a qual pertence a IE da Filial. Rotina 533. IE Subst. Tribut. | CHAVE PRIMÁRIA (PK) | — |
| IESUBSTTRIBUT | VARCHAR2(20) | IE como Substituto na UF e Filial. Rotina 533. IE Subst. Tribut. | OPERACIONAL | — |
| VINCULOPORENDENT | VARCHAR2(1) | Determinar se o vínculo da IE de Substituto deve ser feito por endereço de entrega ou não. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
