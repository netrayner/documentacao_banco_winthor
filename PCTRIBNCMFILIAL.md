# 📊 Tabela: PCTRIBNCMFILIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | CODIGO FILIAL | CHAVE PRIMÁRIA (PK) | — |
| CODNCM | VARCHAR2(20) | CODIGO NCM | CHAVE PRIMÁRIA (PK) | — |
| PERCENTFISICA | NUMBER(7,4) | PERCENTUAL PESSOA FISICA | OPERACIONAL | — |
| PERCENTJURIDICA | NUMBER(7,4) | PERCENTUAL PESSOA JURIDICA | OPERACIONAL | — |
| PERCENTFISICAIMPORTADO | NUMBER(7,4) | % de Pessoa Física para produtos Importados | OPERACIONAL | — |
| PERCENTJURIDICAIMPORTADO | NUMBER(7,4) | % de Pessoa Juridica para produtos importados | OPERACIONAL | — |
| PERCFISICAMUNICNAC | NUMBER(7,4) | % tributos municipais de produtos nacionais para pessoa fisica | OPERACIONAL | — |
| PERCFISICAESTNAC | NUMBER(7,4) | % tributos estaduais de produtos nacionais para pessoa fisica | OPERACIONAL | — |
| PERCJURIDICMUNICNAC | NUMBER(7,4) | % tributos municipais de produtos nacionais para pessoa juridica | OPERACIONAL | — |
| PERCJURIDICESTNAC | NUMBER(7,4) | % tributos estaduais de produtos nacionais para pessoa juridica | OPERACIONAL | — |
| PERCFISICAMUNICIMP | NUMBER(7,4) | % tributos municipais de produtos importados para pessoa física | OPERACIONAL | — |
| PERCFISICAESTIMP | NUMBER(7,4) | % tributos estaduais de produtos importados para pessoa física | OPERACIONAL | — |
| PERCJURIDICMUNICIMP | NUMBER(7,4) | % tributos municipais de produtos importados para pessoa juridica | OPERACIONAL | — |
| PERCJURIDICESTIMP | NUMBER(7,4) | % tributos municipais de produtos importados para pessoa juridica | OPERACIONAL | — |
| CODEX | NUMBER(2,0) | Indica o código da exceção do NCM | OPERACIONAL | — |
| DATAULTIMAALTERACAO | DATE | Data de Ultima Atualização | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
