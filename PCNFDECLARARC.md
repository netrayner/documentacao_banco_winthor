# 📊 Tabela: PCNFDECLARARC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IE | VARCHAR2(9) | Inscrição estadual. | OPERACIONAL | — |
| MES | NUMBER(2,0) | Mês referente a apresentação do danfe. | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano referente a apresentação do danfe. | OPERACIONAL | — |
| NUMORDEM | NUMBER(6,0) | Ordem da nota na lista. | OPERACIONAL | — |
| CHAVE | VARCHAR2(44) | Chave NF-e. | OPERACIONAL | — |
| CODREGISTRO | NUMBER(6,0) | Codigo único para cada registro. | CHAVE PRIMÁRIA (PK) | — |
| DATAIMPORTACAO | DATE | Data da geração do registro. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. | OPERACIONAL | — |
| ORIGEM | VARCHAR2(1) | Origem do registro, se veio do XML ou se foi incluído pelo usuário. | OPERACIONAL | — |
| DTIMPORTACAO | DATE | Data de inclusão do registro. | OPERACIONAL | — |
| RECONHECENF | VARCHAR2(1) | Reconhecimento da Nfe importada. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
