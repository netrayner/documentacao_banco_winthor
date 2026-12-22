# 📊 Tabela: PCDEMONSTRATIVOCTB

> **Descrição (Oracle):** Tabela que armazena as estruturas de demonstrativo contábil.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDEMONST | NUMBER(6,0) | Campo chave que identifica o demonstrativo. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(50) | Campo que descreve o demonstrativo. | OPERACIONAL | — |
| VALORNEGATIVOEXIBIR | VARCHAR2(1) | Campo que identifica se valores negativos deverão exibir sinal negativo ou entre parênteses. | OPERACIONAL | — |
| DFC | VARCHAR2(1) | Compor DFC. | OPERACIONAL | — |
| NOTAEXPLICATIVA | CLOB | Informações da nota explicativa do demonstrativo | OPERACIONAL | — |
| DESCRICAOIMPRESSAO | VARCHAR2(60) | Descrição da impressão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
