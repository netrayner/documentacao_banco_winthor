# 📊 Tabela: PCAUXDIASFINANCEIRO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| NUMDIAFLUXO | NUMBER(3,0) | Dias usados para cálculo de fluxo | OPERACIONAL | — |
| CONSIDERAFDS | NUMBER(1,0) | Parâmetro para definir se considera ou não finais de semana | OPERACIONAL | — |
| TIPODIASFLUXO | NUMBER(1,0) | Parâmetro para definir se o cálculo dos dias fluxos será apenas com dias financeiros | OPERACIONAL | — |
| DATA | DATE | Data do vencimento original | OPERACIONAL | — |
| DTVENCCALC | DATE | Data do vencimento calculada pela FUNC_RETORNADIAUTILFINANCEIRO | OPERACIONAL | — |
| TABELA | VARCHAR2(50) | Nome da tabela que se refere o calculo do dia util. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
