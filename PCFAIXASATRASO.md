# 📊 Tabela: PCFAIXASATRASO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(8,0) | Código da faixa de atraso | CHAVE PRIMÁRIA (PK) | — |
| QTDMINIMADIAS | NUMBER(3,0) | Quantidade mínima | OPERACIONAL | — |
| QTDMAXIMADIAS | NUMBER(3,0) | Quantidade máxima | OPERACIONAL | — |
| CAMINHORELATORIO | VARCHAR2(100) | Caminho do arquivo de relatório | OPERACIONAL | — |
| TIPOGERACAO | VARCHAR2(2) | Tipo de geração do arquivo | OPERACIONAL | — |
| MODELORELATORIO | NUMBER(3,0) | Modelo do relatório utilizado | OPERACIONAL | — |
| ENVIARBOLETO | VARCHAR2(1) | Envia boleto bancário via e-mail | OPERACIONAL | — |
| TIPOOPERACAO | VARCHAR2(1) | Tipo de operação: Por faixa de atraso ou Por faixa de atraso/aviso de vencimento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
