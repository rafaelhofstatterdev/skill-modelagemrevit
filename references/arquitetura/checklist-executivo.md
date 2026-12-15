# Checklist de modelagem e documentação executiva

Use na auditoria inicial e antes de entregar. Itens marcados "decisão" exigem pergunta ao usuário se não houver informação.

## 1. Integridade do modelo
- [ ] Zero paredes sobrepostas, zero instâncias idênticas, zero lajes sobrepostas.
- [ ] Ambientes não colocados apagados; ambientes "não fechados" analisados (não apagar se tiverem rótulo em vista legal).
- [ ] Ambientes com nomes coerentes (ex.: "SHAFT" que recebe portas de suítes é circulação → confirmar).
- [ ] Paredes com topo vinculado a nível; nada solto/flutuando (cobertura!).
- [ ] Níveis com nomes corretos (sem erro de digitação).
- [ ] Vistas/folhas temporárias apagadas.

## 2. Pisos e lajes
- [ ] Laje estrutural em todos os pavimentos.
- [ ] Piso de acabamento por ambiente (laminado quartos; porcelanato áreas molhadas/cozinha/serviço/sacada; contrapiso garagens; paver drenante onde contar permeabilidade).
- [ ] Banheiro com nível acabado ≤ ambientes vizinhos; sacada com desnível/caimento (decisão).
- [ ] Composição dos tipos de piso coerente (laminado não sobre 50 mm de argamassa colante).

## 3. Circulação vertical e fuga (NBR 9077 / IN CBMSC)
- [ ] Escada chega ao pavimento superior em todos os lances; h 16–18 cm; 63 ≤ 2h+p ≤ 64.
- [ ] Patamares ≥ largura da escada.
- [ ] Texto da escada = modelo.
- [ ] Portas da rota de fuga corta-fogo (classe conforme PPCI — decisão).
- [ ] Guarda-corpo 1,10 m; corrimão definido (decisão).
- [ ] Rampa de veículos modelada com inclinação, transições e corte longitudinal (geometria = decisão se não houver desenho).

## 4. Cobertura
- [ ] Sem paredes soltas, portas para o vazio ou paredes sobre escada.
- [ ] Platibanda com altura definida; telhado abaixo do topo da platibanda.
- [ ] Casas de máquinas/reservatório fechados e acessíveis (hall, porta da escada).
- [ ] Texto da planta coerente com o modelo.
- [ ] Detalhes de rufo/calha/chapim (documentação — decisão).

## 5. Áreas molhadas e técnicas
- [ ] Vaso + pia em todo banheiro/lavabo; pia na cozinha.
- [ ] Ventilação de todo banheiro (exterior, prisma ou mecânica indicada em 2D com texto).
- [ ] Central de gás e lixeira fechadas, cobertas, ventilação permanente (NBR 13523).

## 6. Documentação (plantas executivas "OC -")
- [ ] Rótulos "ESCALA 1 - 100 / Nome + Área", sem chamada, todos iguais.
- [ ] Nível em planta ("Nível em PLANTA") abaixo de cada rótulo, sem chamada.
- [ ] Tags "PORTA 1 - 75" / "JANELA 1 - 75" sem chamada em todas as esquadrias.
- [ ] Cotas internas "COTA INTERNA PRETA" nas duas direções de cada ambiente.
- [ ] Cotas externas completas nas 4 faces + total ("COTA CONTINUA PRETA 1/100").
- [ ] Cortes/fachadas com cadeia vertical de níveis e total.
- [ ] **Nenhuma sobreposição de texto/rótulo/nível/tag/cota.**

## 7. Folhas legais ("OL -", coleção PROJETO LEGAL)
- [ ] Cada folha exportada e comparada com o PDF enviado à prefeitura.
- [ ] Elementos novos ocultos; removidos redesenhados em 2D; anotações originais preservadas.
- [ ] Níveis ocultos onde não apareciam.
- [ ] Diferenças inevitáveis (ex.: geometria de escada corrigida) informadas ao usuário.

## 8. Itens que dependem de terceiros (não inventar)
Estrutural (pilares/vigas/eixos), PPCI (PCF, enclausuramento), Código de Obras/Plano Diretor do município (rampas, vagas, ventilação, afastamentos), acústica (NBR 15575), acessibilidade (NBR 9050 / Dec. 9.451), dados de RT/carimbo, detalhamento construtivo (caderno executivo).

## Classificação de não conformidades (auditoria)
Crítico (segurança/inexecutável) · Grave (quantitativo/obra errada) · Moderado · Leve. Para cada NC: localização, IDs, evidência, impacto, correção, critério de aceitação.
