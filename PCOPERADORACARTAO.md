# 📊 Tabela: PCOPERADORACARTAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | VARCHAR2(6) | Campo para armazenar o código da operadora de cartão. | CHAVE PRIMÁRIA (PK) | — |
| OPERADORA | VARCHAR2(100) | Campo para armazenar o nome da operadora de cartão. | OPERACIONAL | — |
| PERCDESC | NUMBER(4,2) | Campo para armazenar o percentual de desconto referente à comissão da operadora e o aluguel da maquineta. | OPERACIONAL | — |
| CODLAYOUTIMP | NUMBER(10,0) | Campo para armazenar o código do layout a ser utilizado para importação de arquivos para conciliação. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Indica o código do cliente. | OPERACIONAL | — |
| CODOPERSITEFWEB | VARCHAR2(6) | Indica o código da operadora SITEFWEB. | OPERACIONAL | — |
| CODBANDEIRA | NUMBER(6,0) | Codigo da Bandeira. | OPERACIONAL | — |
| NOMEBANDEIRA | VARCHAR2(30) | Nome da Bandeira. | OPERACIONAL | — |
| SUBCODIGO | VARCHAR2(6) | Sub Código da Operadora | OPERACIONAL | — |
| CODESTABADIQUIRENTE | VARCHAR2(25) | Codigo estavelacimento adiquerinte | OPERACIONAL | — |
| CODADMCARTAO | VARCHAR2(3) | Código administradora cartão | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração do registro | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de criação do registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
