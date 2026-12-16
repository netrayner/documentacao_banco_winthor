# 📊 Tabela: PCCAMPOLGPD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCAMPO | NUMBER(8,0) | Identificador único | CHAVE PRIMÁRIA (PK) | — |
| CODTABELA | NUMBER(8,0) | Código que referência a tabela PCTABELALGPD | CHAVE ESTRANGEIRA (FK) | [PCTABELALGPD](PCTABELALGPD.md) |
| CODGRUPODADO | NUMBER(8,0) | Código que referência a tabela PCGRUPODADOLGPD | CHAVE ESTRANGEIRA (FK) | [PCGRUPODADOLGPD](PCGRUPODADOLGPD.md) |
| DESCRICAO | VARCHAR2(200) | Descrição do label do campo | OPERACIONAL | — |
| JUSTIFICATIVA | VARCHAR2(200) | Justificativa porque o dado é utilizado | OPERACIONAL | — |
| CAMPO | VARCHAR2(40) | Nome do campo elegível para LGPD | OPERACIONAL | — |
| CLASSIFICACAO | VARCHAR2(100) | "Classificação da informação:  (Execução e contrato, Consentimento, Obrigação legal, Outros)" | OPERACIONAL | — |
| ANONIMIZA | VARCHAR2(1) | Identifica se anoniminiza o campo | OPERACIONAL | — |
| HASH | VARCHAR2(32) | Hash para garantir a fidelidade do dados | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Código da matrícula do usuário que gravou o registro | OPERACIONAL | — |
| DATAHORA | DATE | Data e hora da gravação do registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
