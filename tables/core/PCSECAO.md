# 📊 Tabela: PCSECAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSEC | NUMBER(6,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Descrição | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do identificador do departamento — Cód. Departamento | OPERACIONAL | — |
| QTMAX | NUMBER(10,3) | Quantidade máxima | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo — Tipo de seção | OPERACIONAL | — |
| CODSECNESTLE | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| LINHA | VARCHAR2(20) | Linha do produto | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data exclusão produto | OPERACIONAL | — |
| IDINTEGRACAOCIASHOP | VARCHAR2(250) | Referência da seção no E-commerce CiaShop | OPERACIONAL | — |
| ENVIAECOMMERCE | VARCHAR2(1) | Identifica se o produto será enviado ao e-commerce | OPERACIONAL | — |
| DTULTALTER | DATE | Data da ultima alteração | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data alteracao | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
