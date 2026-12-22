# 📊 Tabela: PCVIGENCIANTSEFAZ

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODVIGENCIA | NUMBER(10,0) | PK da tabela | CHAVE PRIMÁRIA (PK) | — |
| IDENTIFICADOR_NT | VARCHAR2(100) | Identificador da Nota Técnica, usado para busca na tabela | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(20) | Identificador do tipo do documento da NT (NFE/ CTE/ MDFE/ CCE) | OPERACIONAL | — |
| DATAINICIALVIGENCIA | DATE | Data inicial da vigência da NT | OPERACIONAL | — |
| DATAFINALVIGENCIA | DATE | Data final da vigência da NT | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(500) | Campo de descrição livre, para detalhar melhor a NotaTécnica | OPERACIONAL | — |
| UF | VARCHAR2(2) | Unidade Federada da União | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Ambiente de emissão da NFe (A: Ambos, P: Produção, H: Homologação) | OPERACIONAL | — |
| DATAATUALIZACAO | DATE | Data de atualização do registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
