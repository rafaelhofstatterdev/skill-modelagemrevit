# Cálculos hidrossanitários e estrutura do memorial

Sempre mostre a conta completa (fórmula → números → resultado → "atende") no quadro da prancha e no memorial. Valores de norma que não estejam aqui: leia a norma, **não invente**.

## População

- Residencial/hoteleiro: P = dormitórios × 2. Conte os dormitórios no vínculo arquitetônico.
- Comercial/serviços: 1 pessoa / 10 m². Industrial: 1 pessoa / 50 m².
- **Exemplo Fiji:** 9 tipos × 2 aptos × 2 dorm × 2 = **72 pessoas**.
- **PPCI:** a população do PPCI (IN 9, ex. 146) é outra coisa (saídas de emergência). Explique em nota se as duas aparecerem.

## Consumo e reservação

- Consumo per capita: 200 L/pessoa.dia. Piçarras cobra 200 L/pessoa pelo Anexo A (tabela de desempenho).
- C_d = P × 200. **Fiji:** 72 × 200 = 14.400 L/dia.
- **Silitá:** 60% inferior e 40% superior, autonomia de 1 dia. **Fiji:** cisterna enterrada de 15.000 L + superior 2 × 12.300 L de consumo + RTI 2 × 5.050 L (igual ao memorial do PPCI aprovado).
- A RTI é exclusiva do incêndio. A saída de consumo fica acima do volume da RTI. Compatibilize sempre com o PPCI.
- Verificação de manutenção (Silitá): C_4h = C_d / 24 × 4 deve ser menor que a capacidade de cada compartimento.

## Vazão de esgoto (ETE)

- Q = P × c × C, com C = 0,80 (retorno). **Fiji:** 72 × 200 × 0,80 = 11.520 L/dia = 11,52 m³/dia. Q horária = 11,52 / 24 = 0,48 m³/h.
- Decisão do Rafael (Fiji): para a prefeitura, a ETE é apresentada com **localização e vazão**. O equipamento é de projeto específico, com atestado do fabricante (Anexo E).
- Verificação de área reservada (para avisar o Rafael, não para pôr em prancha sem decisão):
  - NBR 7229: TS V = 1000 + N (C·T + K·Lf). Exemplo: C = 160 L, T = 0,5 d, Lf = 1 e K = 65 dão 11.440 L para 72 pessoas.
  - NBR 13969: FA Vu = 1,6 · N · C · T ≈ 9.216 L.
  - Confira K e T nas tabelas da norma conforme a temperatura e o intervalo de limpeza. Se o volume não couber na reserva (ex.: 3,00 × 2,00 m), sinalize.

## Caixa de gordura (NBR 8160)

- Até 2 cozinhas: CG simples ou CGP. De 3 a 12 cozinhas: **CGD** (retenção 120 L). Mais de 12 cozinhas: **CGE**, V = 2N + 20 (L), com N = pessoas servidas.
- **Fiji:** N = 72 → 164 L. Adotada CGE 0,80 × 0,60 × 0,40 m = 192 L.
- **Silitá:** CGE N = 80 → 180 L (adotada 192 L); CGD 120 L (adotada 0,60 × 0,60 × 0,35 = 126 L).
- O volume útil é medido na lâmina abaixo da saída. O detalhe mostra septo, entrada, saída DN 100 e tampa.

## Caixas de inspeção e de areia

- CI 60 × 60 cm. A profundidade depende da cota do coletor. Distância máxima entre CIs e mudanças de direção pela NBR 8160.
- CA 60 × 60 com grelha. A última antes da rede pública tem tampa hermética.

## Lixeira

- Critério usado: 0,05 m³ por unidade habitacional (confirmar com o Código de Obras municipal).
- **Fiji:** 18 UH × 0,05 = 0,90 m³. Existente: 0,935 m² × 2,59 m = 2,42 m³ → atende.
- **Silitá:** 28 × 0,05 = 1,40 m³. Adotado 1,00 × 1,19 × 1,90 = 2,26 m³.
- Exigências: dimensão mínima 1,00 m, área ≥ 1,00 m², altura ≥ 1,10 m (Silitá), ponto de água, ralo, ventilação, revestimento lavável.

## Retenção pluvial (quando exigida)

- A = área do terreno − área permeável. V_r = k × A × i × t.
- **Silitá:** k = 0,15; i = 0,12 m/h; t = 0,5 h → 4,15 m³ (adotado 2 × 2 × 1,10 = 4,40 m³).

## Estrutura do memorial (formato Silitá — ver `templates/memorial-hidrossanitario-exemplo-fiji.html`)

**Capa:** empreendimento, proprietário (CNPJ), endereço, referência gráfica (pranchas e revisão), RT (Leonardo Vargas de Souza, Arquiteto e Urbanista, CAU A165487-0) e data.

1. Identificação e características (tabela: uso, composição, unidades, população, áreas, abastecimento, esgoto, pluviais).
2. Referências técnicas (NBR 8160, 7229, 13969, 10844, 5626, legislação municipal, parecer, arquitetônico/PPCI).
3. Descrição dos sistemas (água, recalque, esgoto/ventilação, gordura, ETE com afastamentos, pluviais, resíduos).
4. Resumo dos dimensionamentos (tabela exigido × adotado × situação).
5. Memorial de cálculo (população, consumo/reservação, vazão/ETE, CG, lixeira, retenção) com as contas em bloco monoespaçado.
6. Critérios de execução.
7. Operação e manutenção (tabela com os períodos).
8. Declarações exigidas (texto exato).
9. Considerações finais, local e data, assinatura do RT.

**Geração do arquivo:** HTML → Word COM:

```powershell
$w=New-Object -ComObject Word.Application; $d=$w.Documents.Open($html)
$d.SaveAs2("$dst.docx",16); $d.ExportAsFixedFormat("$dst.pdf",17); $d.Close(0); $w.Quit()
```

Salve na pasta da revisão (ex.: `SANITÁRIO\Revisao R02\Memorial descritivo e de cálculo - Sanitário R02.docx/.pdf`). Confira as páginas renderizando o PDF com PyMuPDF.
