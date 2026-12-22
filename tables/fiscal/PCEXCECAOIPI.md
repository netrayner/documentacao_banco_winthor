# 📊 Tabela: PCEXCECAOIPI

> **Descrição (Oracle):** Gravar as execeções utilizada para tributar o IPI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODEXCECAO | NUMBER(8,0) | Gravar o código da exceção inclusa | CHAVE PRIMÁRIA (PK) | — |
| TIPO1 | VARCHAR2(2) | Cliente Suframa: O usuário escolherá se o cliente será cliente Suframa ou não: "Sim" / "Não" | OPERACIONAL | — |
| VALOR1 | VARCHAR2(10) | Produto importado: O usuário escolherá se o produto tratado na exceção ser importando ou não. Dominio: "Sim" / "Não" | OPERACIONAL | — |
| CODFIGURAIPI | NUMBER(8,0) | Código da figura que está relacionada | OPERACIONAL | — |
| CODFIGURAIPIEXCECAO | NUMBER(8,0) | Código da figura que será redirecionado | OPERACIONAL | — |
| TIPO2 | VARCHAR2(2) | Cliente Suframa: O usuário escolherá se o cliente será cliente Suframa ou não: "Sim" / "Não" | OPERACIONAL | — |
| VALOR2 | VARCHAR2(10) | Produto importado: O usuário escolherá se o produto tratado na exceção ser importando ou não. Dominio: "Sim" / "Não" | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
