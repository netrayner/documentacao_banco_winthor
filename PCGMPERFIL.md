# 📊 Tabela: PCGMPERFIL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código do perfil | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(50) | Descrição do perfil | OPERACIONAL | — |
| TIPOIDENTIDADE | VARCHAR2(1) | Tipo de identidade do colaborador | OPERACIONAL | — |
| TIPOBONUS | VARCHAR2(1) | Tipo de bonus utilizado para esse colaborador | OPERACIONAL | — |
| FIXO | NUMBER(3,0) | Percentual de remuneração fixo | OPERACIONAL | — |
| VARIAVEL | NUMBER(3,0) | Percentual de remuneração variável | OPERACIONAL | — |
| DATAEXCLUSAO | DATE | Data da exclusão do perfil | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
