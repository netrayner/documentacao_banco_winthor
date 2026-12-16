# 📊 Tabela: PCCONTADOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONTADOR | NUMBER(5,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NOME_CONTADOR | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| CRC | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| RG | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| ENDERECO | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| BAIRRO | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CEP | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| TELEFONE01 | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| TELEFONE02 | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| CELULAR | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| EMAIL | VARCHAR2(70) | Sem descrição | OPERACIONAL | — |
| TIPOINSCRICAO | VARCHAR2(4) | Indica o tipo de inscrição do contador. | OPERACIONAL | — |
| CNPJ_CPF_CEI | VARCHAR2(15) | Indica o numero da inscrição do contador. | OPERACIONAL | — |
| TIPOCONTADOR | VARCHAR2(1) | Indica se e Contador ou Téc. Contabilidade. | OPERACIONAL | — |
| DTVALIDADECRC | DATE | Data de validade do CRC. | OPERACIONAL | — |
| QUALIFICACAOASSINANTE | NUMBER(5,0) | Qualificação do Assinante essa opção deverá apresentar a tabela de ¿Qualificação do Assinante¿ do sped | OPERACIONAL | — |
| REPRESENTANTE | CHAR(1) | Representante Legal da Empresa | OPERACIONAL | — |
| SEQUENCIACRC | VARCHAR2(20) | Sequencia do CRC | OPERACIONAL | — |
| DTVALIDADEDHPC | DATE | Dt. Validade DHPC | OPERACIONAL | — |
| UFCRC | VARCHAR2(2) | UF do orgão emissor do CRC | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
