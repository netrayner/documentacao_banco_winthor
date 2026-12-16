# 📊 Tabela: PCOBRIGACAOFISCAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODOBRFISCAL | NUMBER(6,0) | Codigo obrigação fiscal | CHAVE PRIMÁRIA (PK) | — |
| DESCOBRFISCAL | VARCHAR2(60) | Descricao da obrigação fiscal | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo da obrgiação | OPERACIONAL | — |
| UF | VARCHAR2(2) | UF | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Cidade da obrigação | OPERACIONAL | — |
| CONSIDERADIAUTIL | VARCHAR2(1) | Obrigação em dias uteis | OPERACIONAL | — |
| CONSIDERASABADOUTIL | VARCHAR2(1) | Considera sabado como dia util | OPERACIONAL | — |
| QTDIASLEMBRETE | NUMBER(3,0) | Lembrar apartir de quantos dias | OPERACIONAL | — |
| QTDIASAVISO | NUMBER(3,0) | Enviar avisos com o intervalo de quantos dias | OPERACIONAL | — |
| CONTINUALEMBRETEAPOSVENC | VARCHAR2(1) | Lembrar após o vencimento | OPERACIONAL | — |
| DESCARTARAGENDA | VARCHAR2(1) | Descartar agenda | OPERACIONAL | — |
| OBSOBRFISCAL | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
