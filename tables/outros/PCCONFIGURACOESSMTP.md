# 📊 Tabela: PCCONFIGURACOESSMTP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Identificador único para a configuração | CHAVE PRIMÁRIA (PK) | — |
| HOSTSMTP | VARCHAR2(100) | Host de SMTP | OPERACIONAL | — |
| PORTASMTP | NUMBER(10,0) | Porta do servidor SMTP | OPERACIONAL | — |
| SENHAEMAIL | VARCHAR2(100) | Senha de usuario do servidor SMTP | OPERACIONAL | — |
| USUARIOEMAIL | VARCHAR2(100) | Usuario do servidor SMTP | OPERACIONAL | — |
| DOMINIOEMAIL | VARCHAR2(100) | Dominio para envio de email | OPERACIONAL | — |
| EMAILCOPIA | VARCHAR2(100) | Endereço de email para envio de copia | OPERACIONAL | — |
| EMAILRESPOSTA | VARCHAR2(100) | Endereço de email para resposta | OPERACIONAL | — |
| EMAILREMETENTE | VARCHAR2(100) | Endereço de email remetente | OPERACIONAL | — |
| NOMEREMETENTE | VARCHAR2(100) | Nome do remetente do email | OPERACIONAL | — |
| ATIVARSSL | VARCHAR2(1) | Ativar SSL para configuraçao S ou N | OPERACIONAL | — |
| ATIVARTLS | VARCHAR2(1) | Ativar TLS para configuraçao S ou N | OPERACIONAL | — |
| CONFIG_IMPORTACAO | VARCHAR2(1) | Indica com S ou N se a configuração foi importada | OPERACIONAL | — |
| CONFIG_DEFAULT | VARCHAR2(1) | Indica com S ou N se a configuração é a padrão para envio | OPERACIONAL | — |
| CONFIG_ATIVO | VARCHAR2(1) | Indica com S ou N se a configuração está em funcionamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
