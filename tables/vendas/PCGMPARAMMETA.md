# 📊 Tabela: PCGMPARAMMETA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da parametrização | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(255) | Descrição da parametrização | OPERACIONAL | — |
| TIPO | VARCHAR2(3) | Tipo da parametrização: Sec ou Pri | OPERACIONAL | — |
| CODPERFIL | NUMBER(10,0) | Código do perfil da parametrização | CHAVE ESTRANGEIRA (FK) | [PCGMPERFIL](../outros/PCGMPERFIL.md) |
| ABRANGENCIA | VARCHAR2(3) | Abrangencia das entidades da parametrização | OPERACIONAL | — |
| CODPERIODO | NUMBER(10,0) | Código do periodo utilizado na parametrização | CHAVE ESTRANGEIRA (FK) | [PCGMPERIODO](../outros/PCGMPERIODO.md) |
| SITUACAO | VARCHAR2(1) | Situação da parametrização | OPERACIONAL | — |
| METEDITCOLAB | VARCHAR2(1) | Se meta poderá ser editada pelo próprio colaborador | OPERACIONAL | — |
| METAPROVSUPIMED | VARCHAR2(1) | Se meta poderá ser aprovada pelo superior imediato do colaborador | OPERACIONAL | — |
| METAPROVMAISINSTSUP | VARCHAR2(1) | Se meta poderá ser aprovada por mais uma instância superior | OPERACIONAL | — |
| VERIFICAITEMNOVO | VARCHAR2(1) | Se irá verificar a existencia de itens novos para serem incluidos na meta | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Matricula do usuário do sistema | OPERACIONAL | — |
| DATAEXCLUSAO | DATE | Data da exclusão | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial da parametrização | OPERACIONAL | — |
| CODPARAMMETABASEDESD | NUMBER(10,0) | Código da parametrização utilizada como base para a criação de outra, por meio de agrupamento. | OPERACIONAL | — |
| CODPARAMMETABASEAGRUPADO | NUMBER(10,0) | Código da parametrização utilizada como base para a criação de outra, por meio de agrupamento. | OPERACIONAL | — |
| CODPARAMMETAREPLICADO | NUMBER(10,0) | Código da parametrização utilizada como base para a criação de outra, apenas replicando | OPERACIONAL | — |
| USABASEDADOSHISTORICO | VARCHAR2(2) | Se meta utiliza dados históricos para o valor do previsto | OPERACIONAL | — |
| ORIGEMDADOSHISTORICO | VARCHAR2(2) | De qual perfil utiliza origem dos dados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
