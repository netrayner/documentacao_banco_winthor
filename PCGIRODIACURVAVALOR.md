# 📊 Tabela: PCGIRODIACURVAVALOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| TIPOMEDIDA | VARCHAR2(1) | Tipo da medida: Faturamento ou Quantidade | CHAVE PRIMÁRIA (PK) | — |
| CHAVE | VARCHAR2(30) | Código da chave | CHAVE PRIMÁRIA (PK) | — |
| CHAVECURVA | VARCHAR2(30) | Código da chave: Curva | OPERACIONAL | — |
| CHAVESUBCURVA | VARCHAR2(30) | Código da chave: SubCurva | OPERACIONAL | — |
| CHAVEFREQUENCIA | VARCHAR2(30) | Código da chave: Frequência | OPERACIONAL | — |
| VALOR | NUMBER(18,6) | Valor da configuração | OPERACIONAL | — |
| DIASANALISECURVA | NUMBER(4,0) | Dias de análise da curva | OPERACIONAL | — |
| DTCONSOLIDACAO | DATE | Data da consolidação | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOCAD | NUMBER(8,0) | Código do usuário que cadastrou | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
