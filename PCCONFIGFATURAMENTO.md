# 📊 Tabela: PCCONFIGFATURAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONFIGURACAO | NUMBER(6,0) | Identificador da tabela | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| AUTOMACAO | VARCHAR2(1) | Campo destinada a identificar se a configuracao será aplicada ao faturamento de forma automática | OPERACIONAL | — |
| GATILHOINICIAL | NUMBER(4,0) | Gatilho utilizado para realizar faturamento de forma automática | OPERACIONAL | — |
| GATILHOFILIAL | NUMBER(4,0) | Gatilho destinado para encerrar o faturamento automatico | OPERACIONAL | — |
| CODCOBRANCA | VARCHAR2(4) | Código de cobranca | OPERACIONAL | — |
| CODTRANSPORTADORA | NUMBER(6,0) | Código da transportadora | OPERACIONAL | — |
| TIPOFATURAMENTO | VARCHAR2(3) | Tipo do faturamento Ex: Pedido = P Carga = C | OPERACIONAL | — |
| COMPLEMENTO1 | VARCHAR2(4000) | Complemento do faturamento 1 | OPERACIONAL | — |
| COMPLEMENTO2 | VARCHAR2(4000) | Complemento do faturamento 2 | OPERACIONAL | — |
| COMPLEMENTO3 | VARCHAR2(4000) | Complemento do faturamento 3 | OPERACIONAL | — |
| CODCONFERENTE | NUMBER(8,0) | Código do conferente da mercadoria | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário com permissão a realizar o faturamento automático | OPERACIONAL | — |
| VALIDAGATILHOINDEPENDENTE | VARCHAR2(1) | Validar gatilhos da tabela PCCONFIGFATURAMENTOGATILHO independente do gatilho inicial ou final | OPERACIONAL | — |
| QTDMAXFAT | NUMBER(3,0) | Definir em dias o prazo para considerar vendas no faturamento automatico | OPERACIONAL | — |
| VALIDAGATILHORCA | VARCHAR2(1) | Validar gatilhos da tabela PCCONFIGFATURAMENTOGATILHO independente do gatilho inicial ou final | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
