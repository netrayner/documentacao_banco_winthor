# 📊 Tabela: PCDMPL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDMPL | NUMBER(10,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição | OPERACIONAL | — |
| VALORNEGATIVOEXIBIR | VARCHAR2(1) | Exibir valor negativo | OPERACIONAL | — |
| DLPA | VARCHAR2(1) | Estrutura é DLPA | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Exibe o ano das configurações DMPL e DLPA | OPERACIONAL | — |
| DESCRICAOIMP | VARCHAR2(100) | Descrição para impressão da DMPL/DLPA | OPERACIONAL | — |
| NOTAEXPLICATIVA | CLOB | Informações da nota explicativa do demonstrativo | OPERACIONAL | — |
| GERARAUTOMATICO | VARCHAR2(1) | Indica se a estrutura de DMPL/DPLA será executada automáticamente | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Plano de conta utilizado para criar a estrutura automática | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
