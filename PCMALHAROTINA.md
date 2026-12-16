# 📊 Tabela: PCMALHAROTINA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMALHAROTINAS | NUMBER(6,0) | Código de identificador | CHAVE PRIMÁRIA (PK) | — |
| CODMALHA | NUMBER(6,0) | Código de identificação da malha | CHAVE ESTRANGEIRA (FK) | [PCMALHA](PCMALHA.md) |
| CODROTINA | NUMBER(6,0) | Código de identificação da rotina do agendamento | CHAVE ESTRANGEIRA (FK) | [PCROTINAAGENDAMENTO](PCROTINAAGENDAMENTO.md) |
| PASSO | NUMBER(2,0) | Identificador da ordem da execução da rotina | OPERACIONAL | — |
| DELAY | NUMBER(4,0) | Tempo de espera para executar a rotina | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
