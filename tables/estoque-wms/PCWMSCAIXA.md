# 📊 Tabela: PCWMSCAIXA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCAIXA | NUMBER(8,0) | Código da Caixa. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(100) | Descrição da Caixa. | OPERACIONAL | — |
| ALTURA | NUMBER(8,2) | Altura da Caixa. | OPERACIONAL | — |
| LARGURA | NUMBER(8,2) | Largura da Caixa. | OPERACIONAL | — |
| COMPRIMENTO | NUMBER(8,2) | Comprimento da Caixa. | OPERACIONAL | — |
| VOLUME | NUMBER(15,8) | Volume da Caixa . | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação da Caixa. | OPERACIONAL | — |
| TAMANHO | VARCHAR2(1) | Tamanho da caixa - P - Pequena ,M - Média, G - Grande | OPERACIONAL | — |
| MATERIALCAIXA | VARCHAR2(2) | Material da caixa: PA - PAPELÃO, PL - PLÁSTICA | OPERACIONAL | — |
| RETORNAVEL | VARCHAR2(1) | Se caixa é retornável: S - Sim, N - Não. | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | D  - Disponível,  U - Utilizado, C - Em Conferencia, T - Em Trânsito, A - Avariado,  E - Extraviado. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
