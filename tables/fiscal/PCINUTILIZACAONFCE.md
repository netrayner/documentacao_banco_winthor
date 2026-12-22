# 📊 Tabela: PCINUTILIZACAONFCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(6) | Código Filial | CHAVE PRIMÁRIA (PK) | — |
| DTHORAPROCESSAMENTO | DATE | Data do processamento | OPERACIONAL | — |
| JUSTIFICATIVA | VARCHAR2(256) | Justificativa da inutilização | OPERACIONAL | — |
| NUMNOTAINICIAL | NUMBER(10,0) | Nº da nota Inicial | CHAVE PRIMÁRIA (PK) | — |
| NUMNOTAFINAL | NUMBER(10,0) | Nº da Nota final | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(6,0) | Ano | CHAVE PRIMÁRIA (PK) | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário | OPERACIONAL | — |
| PROTOCOLOINUTILIZACAO | VARCHAR2(20) | Nº do protocolo da inutiilzação | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Ambiente do envio da inutilização | OPERACIONAL | — |
| DATA | DATE | Data da inutilizacao NFCe. | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | numero do caixa | OPERACIONAL | — |
| SERIE | VARCHAR2(6) | Série vinculada a um caixa | CHAVE PRIMÁRIA (PK) | — |
| EXPORTADO | VARCHAR2(1) | Indica se o registro foi exportado (S/N). | OPERACIONAL | — |
| POSICAO | VARCHAR2(1) | Posição/status da inutilização. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
