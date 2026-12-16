# 📊 Tabela: PCSPEDECFM410

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador único do registro (PK) | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Cód da filial do lançamento | OPERACIONAL | — |
| TIPOPERIODO | CHAR(1) | T = período trimestral ou A = período anual | OPERACIONAL | — |
| PERIODOLANC | NUMBER(2,0) | 1 a 4 para período trimestral e 1 a 12 para período anual | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano do lançamento | OPERACIONAL | — |
| IDM010 | NUMBER(8,0) | ID da conta relacionada. Refere-se à tabela PCSPEDECFM010 | CHAVE ESTRANGEIRA (FK) | [PCSPEDECFM010](PCSPEDECFM010.md) |
| VALOR | NUMBER(22,4) | Valor do lançamento | OPERACIONAL | — |
| INDICADORLANCAMENTO | VARCHAR2(2) | Pode ser: BC = Base de calculo negativa da CSLL (débito), CR = Crédito, DB = Débito ou PF = Prejuízo do Exercício (débito) | OPERACIONAL | — |
| IDM010CONTRAPARTIDA | NUMBER(8,0) | ID da conta de contrapartida. Refere-se à tabela PCSPEDECFM010 | CHAVE ESTRANGEIRA (FK) | [PCSPEDECFM010](PCSPEDECFM010.md) |
| HISTORICO | VARCHAR2(200) | Motivo ou finalidade do lançamento | OPERACIONAL | — |
| REALIZACAOVALORES | CHAR(1) | Realizacao de valores cuja tributação tenha sido diferida. Utilizado nos casos de mudança de tributação para presumido e retorno para real. S=Sim ou N=Não | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação do registro no banco de dados | OPERACIONAL | — |
| IDORIGINAL | VARCHAR2(32) | ID da origem quando o lançamento é copiado do LALUR para LACS | OPERACIONAL | — |
| TIPOTRIBUTO | CHAR(1) | I=Imposto de Renda Pessoa Jurídica | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
