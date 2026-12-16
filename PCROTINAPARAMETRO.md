# 📊 Tabela: PCROTINAPARAMETRO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(6,0) | Código da rotina | CHAVE PRIMÁRIA (PK) | — |
| COMPONENTE | VARCHAR2(50) | Componente que receberá o valor | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição do parâmetro | OPERACIONAL | — |
| VALOR | VARCHAR2(100) | Valor do parâmetro | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário alterou | OPERACIONAL | — |
| SECAO | VARCHAR2(50) | Seção ou aba, local onde se encontra o componente que será controlado. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
