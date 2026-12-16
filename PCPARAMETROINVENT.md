# 📊 Tabela: PCPARAMETROINVENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPARAM | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| QUANTIDADEESTOQUE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TIPOINVENTARIO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| INPUTPRIMEIRACONTAGEM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TIPOCHECAGEMQTDE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CONFERENCIACEGAQTDE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TIPOCHECAGEMVALIDADE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CONFERENCIACEGAVALIDADE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| UNIDADEMEDIDAPICKING | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| UNIDADEMEDIDAPULMAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| INPUTINVENTARIO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| QUANTIDADEESTOQUEINICIAL | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| QUANTIDADEESTOQUEFINAL | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCINCLUSAO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DATAULTALTER | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| UTILIZACONTROLEEQUIPE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VISUALIZADADOSPRODLISTA | VARCHAR2(1) | Visualização dos dados do produto na listagem de contagem | OPERACIONAL | — |
| INFORMALOTE | VARCHAR2(1) | Informa se o número de lote será validado. | OPERACIONAL | — |
| INICIARFINALIZAROS | VARCHAR2(1) | Informa se o usuário irá obrigatoriamente iniciar e finalizar contagem de OS. | OPERACIONAL | — |
| ESTOQUECONTABIL | VARCHAR2(2) | Parâmetro para Atualizar/Movimentar Estoque Contábil | OPERACIONAL | — |
| VALIDARPRODUTOEXCLUIDO | VARCHAR2(1) | Este campo define que todo produto que for excluído no inventário, o sistema não deve permitir encerrar o inventário com pendência. | OPERACIONAL | — |
| NAOZERAPRODNAOCONTNOSEND | VARCHAR2(1) | Não zerar produtos não contados nos endereços | OPERACIONAL | — |
| TODOSITENSENDMISTO | VARCHAR2(1) | Inserir todos os itens do endereço misto no inventário | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
