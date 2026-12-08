# SismoDelta

[English](../../README.md)

SismoDelta mostra o que mudou nos registros de terremotos desde a captura anterior. Quem mantém um mapa ou boletim pode ver quais IDs entraram no feed e quais tiveram magnitude, profundidade ou status de revisão alterados, sem comparar planilhas.

Usa o feed global M4,5+ dos últimos sete dias do USGS. Requer Python 3.12 ou superior com o módulo `sqlite3` da biblioteca padrão. A captura exige acesso à internet. A comparação e a demonstração funcionam offline.

## Demonstração em cinco comandos

Na raiz do repositório, comece com um banco vazio. As amostras em `demo/` são sintéticas. Inglês é o idioma padrão. Passe `--lang pt-BR` antes do subcomando para obter mensagens e boletins em português.

```sh
python bulletin.py --db demo.sqlite --lang pt-BR ingest demo/first.geojson
python bulletin.py --db demo.sqlite --lang pt-BR ingest demo/second.geojson
python bulletin.py --db demo.sqlite --lang pt-BR report
python bulletin.py --db demo.sqlite --lang pt-BR ingest demo/second.geojson
python bulletin.py --db demo.sqlite report --format json
```

```text
- Novo | demo-novo / Região de demonstração C | magnitude 4.7, profundidade 10.0 km, status automatic
- Revisão | demo-revisado / Região de demonstração A | magnitude 4.8 -> 5.1, profundidade 12.0 km -> 18.4 km, status automatic -> reviewed
Total | Novos 1 | Revisados 1
```

O reprocessamento adiciona zero capturas e zero observações. O boletim em texto permanece igual.

## Integração em JSON

`report --format json` imprime um objeto JSON com `schema_version`, `source_feed`, `ready`, as datas UTC das duas capturas em `previous_generated_at` e `current_generated_at`, `counts` e `events`. Cada evento tem `id`, `place`, `kind` (`new` ou `revised`), os valores atuais em `values` e as diferenças em `changes`, com `before` e `after`. `depth` está em quilômetros e `null` representa um valor indisponível. `changes` é vazio para um ID novo. Antes da segunda captura, `ready` é `false` e os totais são zero. As chaves do JSON, IDs e valores da fonte são iguais nos dois idiomas.

## Reprodução com capturas reais

As duas capturas em `snapshots/` foram geradas em 4 de dezembro de 2026 às 15h52min43s e 15h53min23s de São Paulo, segundo `metadata.generated`. Cada uma contém 130 registros. Nesse intervalo o boletim indica zero eventos novos e zero revisões nos campos monitorados. O boletim exibe as datas em UTC.

```sh
python bulletin.py --db live.sqlite ingest snapshots/first.geojson
python bulletin.py --db live.sqlite ingest snapshots/second.geojson
python bulletin.py --db live.sqlite report
```

Para coletar outras duas capturas, execute os comandos de captura em momentos diferentes. Confirme que a segunda tem um `metadata.generated` posterior. Use um banco vazio para iniciar a comparação com esse novo par.

```sh
python bulletin.py capture snapshots/next-first.geojson
python bulletin.py capture snapshots/next-second.geojson
python bulletin.py --db next.sqlite ingest snapshots/next-first.geojson
python bulletin.py --db next.sqlite ingest snapshots/next-second.geojson
python bulletin.py --db next.sqlite report
```

## Regras de comparação

- A primeira captura estabelece a linha de base. As importações seguintes seguem a ordem de `metadata.generated`.
- Para cada `feature.id` presente na captura atual, o SQLite busca a última observação anterior. Um ID sem histórico aparece como novo, mesmo quando o terremoto ocorreu antes do último boletim.
- Registros ausentes ficam fora do boletim e permanecem no histórico. Se um ID reaparecer, a comparação usa seus últimos valores observados.
- O SHA-256 identifica reprocessamentos do mesmo conteúdo, mesmo com outro nome de arquivo. Cada importação grava a captura e suas observações em uma transação.
- O identificador preferencial do USGS pode mudar. A comparação usa o ID exato, então uma troca de ID pode aparecer como entrada nova. O boletim também só observa as versões presentes nas capturas feitas. [Campos do catálogo ComCat](https://earthquake.usgs.gov/data/comcat/data-eventterms.php#id)

## Testes e manutenção

```sh
python -m unittest discover -s tests -v
```

Os mesmos testes offline rodam no GitHub Actions em Windows e Linux com Python 3.12 e 3.14. Para contexto de produto e manutenção, comece pelo [resumo do projeto](PROJECT_BRIEF.md) e pelo [guia de trabalho](AGENTS.md).

## Fonte

Crédito dos dados reais ao U.S. Geological Survey (USGS). O feed é atualizado a cada minuto. O USGS informa que os dados que produz são de domínio público nos Estados Unidos e solicita crédito à fonte. [Feed GeoJSON](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson) · [Formato e frequência](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php) · [Direitos e créditos](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits)
