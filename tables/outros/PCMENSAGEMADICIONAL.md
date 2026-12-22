# 📊 Tabela: PCMENSAGEMADICIONAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMENSAGEM | NUMBER(6,0) | Código da mensagem. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(180) | Descricao da mensagem. | OPERACIONAL | — |
| MOVIMENTO | VARCHAR2(3) | E = Entrada/ S = Saida/ C = CTe/ M = MDFe/ EF = Entrada obsFisco/ SF = Saida obsFisco | OPERACIONAL | — |
| SQL | CLOB | Contém o SQL do usuário. | OPERACIONAL | — |
| MENSAGEMATIVA | VARCHAR2(1) | Define se a mensagem esta ativa ou não | OPERACIONAL | — |
| OBRIGATORIA | VARCHAR2(1) | Identifica mensagens obrigatórias no xml, estas não são desativadas pelo DocFiscal | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
