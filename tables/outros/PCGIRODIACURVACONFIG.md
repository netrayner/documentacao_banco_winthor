# 📊 Tabela: PCGIRODIACURVACONFIG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| TIPOMEDIDA | VARCHAR2(1) | Tipo da medida: Faturamento ou Quantidade | CHAVE PRIMÁRIA (PK) | — |
| TIPOTABELA | VARCHAR2(50) | Tipo da tabela: Curva, sub-curva ou frequência | CHAVE PRIMÁRIA (PK) | — |
| CHAVE | VARCHAR2(30) | Chave do registro conforme o tipo da tabela | CHAVE PRIMÁRIA (PK) | — |
| UTILIZA | VARCHAR2(1) | Utiliza ou não na configuração | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOCAD | NUMBER(8,0) | Código do usuário que cadastrou | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
