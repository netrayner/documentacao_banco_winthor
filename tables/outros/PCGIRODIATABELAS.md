# 📊 Tabela: PCGIRODIATABELAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPOTABELA | VARCHAR2(50) | Tipo da tabela: Curva, sub-curva ou frequência | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(100) | Descrição da tabela | OPERACIONAL | — |
| CHAVE | VARCHAR2(30) | Código do registro | CHAVE PRIMÁRIA (PK) | — |
| ORDEM | NUMBER(6,0) | Ordem de execução | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOCAD | NUMBER(8,0) | Código do usuário que cadastrou | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
