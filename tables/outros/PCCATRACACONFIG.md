# 📊 Tabela: PCCATRACACONFIG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| MODELO | VARCHAR2(30) | Modelo de catraca | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| DIRETORIO | VARCHAR2(300) | Diretório onde será gravando os arquivos de comunicação | OPERACIONAL | — |
| IP | VARCHAR2(150) | Endereço IP de comunicação com o webservice | OPERACIONAL | — |
| PORTA | NUMBER(6,0) | Porta do endereço de comunicação | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(300) | Observação sobre a catraca | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Catraca ativa | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário de incluiu | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |
| CODCATRACA | NUMBER(6,0) | Código do cadastro da catraca | CHAVE PRIMÁRIA (PK) | — |
| RETIRARESPACOXML | VARCHAR2(1) | Retirar espaço no arquivo XML gerado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
