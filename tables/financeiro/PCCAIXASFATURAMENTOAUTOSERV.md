# 📊 Tabela: PCCAIXASFATURAMENTOAUTOSERV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCAIXA | NUMBER(4,0) | Número do caixa. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Descrição do caixa. | OPERACIONAL | — |
| USUARIO | VARCHAR2(10) | Usuário do banco de dados. | OPERACIONAL | — |
| SENHA | VARCHAR2(8) | Senha do banco de dados. | OPERACIONAL | — |
| ENDERECO | VARCHAR2(15) | Endereço do caixa. | OPERACIONAL | — |
| SENHAVNC | VARCHAR2(20) | Senha do VNC. | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Situação do caixa dentro do ambiente de faturamento. | OPERACIONAL | — |
| NOMESERVICOBANCO | VARCHAR2(40) | Nome do serviço do banco de dados. | OPERACIONAL | — |
| SENHABANCO | VARCHAR2(30) | Senha do banco de dados. | OPERACIONAL | — |
| USUARIOBANCO | VARCHAR2(30) | Usuário do banco de dados. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
