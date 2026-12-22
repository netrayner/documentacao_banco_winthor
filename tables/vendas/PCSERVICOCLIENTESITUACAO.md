# 📊 Tabela: PCSERVICOCLIENTESITUACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| FONTE | VARCHAR2(255) | Fonte de origem deste endereço | OPERACIONAL | — |
| STATUS | VARCHAR2(255) | Situação cadastral | OPERACIONAL | — |
| CODCLIENTE | NUMBER(10,0) | Codigo identificador do cliente | CHAVE ESTRANGEIRA (FK) | [PCSERVICOCLIENTE](PCSERVICOCLIENTE.md) |
| DATAREGISTRO | DATE | Data do registro | OPERACIONAL | — |
| DATAENCERRAMENTO | DATE | Data do enceramento de atividade | OPERACIONAL | — |
| STATUSNORMALIZADO | VARCHAR2(50) | Situação cadastral normalizada | OPERACIONAL | — |
| DATAULTIMACONSULTA | DATE | Data da ultima consulta da empresa no cadastral | OPERACIONAL | — |
| INFORMACOESADICIONAIS | CLOB | Informações adicionais | OPERACIONAL | — |
| INSCRICAOESTADUAL | VARCHAR2(50) | Inscrição estadual | OPERACIONAL | — |
| DATAALTERACAOCADASTRO | DATE | Data da ultima alteração da empresa no cadastral | OPERACIONAL | — |
| CODSITUACAO | NUMBER(10,0) | Código de identificação do endereço | CHAVE PRIMÁRIA (PK) | — |
| RESPONSAVELALTERACAOCADASTRO | VARCHAR2(255) | Nome do responsavel pela alteração do cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
