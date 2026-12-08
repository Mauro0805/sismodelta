# Resumo do projeto

SismoDelta é um boletim de diferenças para quem mantém mapas e boletins sísmicos. O feed móvel oferece a visão atual dos registros. A equipe editorial precisa identificar as entradas e revisões entre capturas para decidir o que atualizar.

**Público primário.** Uma pessoa que mantém um mapa ou boletim e pode executar uma CLI. O JSON atende scripts que consomem o boletim.

**Dentro do escopo.** Captura do GeoJSON global M4,5+ dos últimos sete dias, armazenamento local em SQLite, comparação pelo ID do catálogo, três campos monitorados, relatório em texto e JSON e reprodução offline com amostras.

**Fora do escopo.** Previsão, alertas de emergência, mapa próprio, interface web, coleta agendada, catálogo histórico completo e reconciliação automática de IDs de fornecedores. O roteiro pessoal de entrevista fica em arquivo local ignorado.

**Arquitetura atual.** O GeoJSON bruto é validado. O SQLite guarda as capturas e observações datadas. Uma consulta encontra a última observação anterior de cada ID. Texto e JSON usam o mesmo resultado. Uma eventual separação em módulos segue os critérios do [roadmap](ROADMAP.md).

As [metas](GOALS.md) descrevem a evidência de valor. Os [requisitos](REQUIREMENTS.md) definem o comportamento que a entrega deve preservar.
