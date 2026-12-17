# 📊 Tabela: PCSERVIDORDELOJA

> **Descrição (Oracle):** Tabela de Servidores de Loja

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial. | CHAVE PRIMÁRIA (PK) | — |
| EXIBIRCAIXASMONITORAMENTO | VARCHAR2(1) | Indica se exibe ou não os caixas da filial no monitoramentos de caixas. | OPERACIONAL | — |
| PERCENTUALCRITICO | NUMBER(3,0) | Percentual de registros não recebidos que indica que o caixa está em estado crítico ou não. | OPERACIONAL | — |
| TIPODESERVIDOR | VARCHAR2(2) | Indica o tipo de servidor para a filial. | OPERACIONAL | — |
| ENDERECO | VARCHAR2(100) | Endereço do banco de dados central. | OPERACIONAL | — |
| USUARIOBANCO | VARCHAR2(40) | Usuário do banco de dados central. | OPERACIONAL | — |
| SENHABANCO | VARCHAR2(40) | Senha do banco de dados central. | OPERACIONAL | — |
| NOMEDOSERVICO | VARCHAR2(40) | Nome do serviço do banco de dados central. | OPERACIONAL | — |
| EXIBIRCAIXASBLOQUEADOS | VARCHAR2(1) | Indica se o sistema deve exibir caixas bloqueados (S/N). | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
