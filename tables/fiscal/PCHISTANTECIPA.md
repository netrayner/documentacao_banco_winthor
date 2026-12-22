# 📊 Tabela: PCHISTANTECIPA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ACAO | VARCHAR2(15) | Ação executada: Inserção ou Alteração | OPERACIONAL | — |
| TABELA | VARCHAR2(30) | Tabela aonde o registro vai ser alterado ou inserido | OPERACIONAL | — |
| MATRICULAUSUARIO | NUMBER(4,0) | Mátricula do usuário logado na WTA | OPERACIONAL | — |
| ANTIGO | CLOB | Informações dos campos anteriores a alteração dos dados | OPERACIONAL | — |
| NOVO | CLOB | Informações dos campos posteriores a alteração ou inserção dos dados | OPERACIONAL | — |
| DTALTER | TIMESTAMP(6) | Data da alteração dos dados | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Número da prestação do título que esta sendo alterado ou inserido | OPERACIONAL | — |
| HISTORICO | VARCHAR2(100) | Histórico com as informações resumidas da operação realizada | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de saída do título que esta sendo alterado ou inserido | OPERACIONAL | — |
| OPERACAO | NUMBER(2,0) | Código de operação da API do antecipa realizada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
