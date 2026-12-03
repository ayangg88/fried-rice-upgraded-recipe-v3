from pathlib import Path

RECIPE = """Charred Miso-Butter Mushroom and Bacon Fried Rice
3 cups/450 g cold day-old cooked rice
Mix 1 tbsp white miso, 1 tbsp mirin, 1 tsp soy, 1 tsp rice vinegar, 1 tsp honey, 1 tbsp water.
100 g smoked bacon, diced; 150 g shiitake, sliced; 80 g edamame
1 egg, beaten; 3 garlic cloves, sliced; 2 scallions, sliced; 1 tsp ginger
1 tbsp butter; 1 tsp sesame seeds; 1 tbsp crispy garlic
1. Medium: fry bacon 4 min until crisp; remove, keep fat.
2. High: fry garlic 30 sec until golden; remove.
3. High: sear shiitake in bacon fat 3 min untouched until charred; add edamame, scallions, ginger 1 min.
4. High: add rice, press flat 2 min for smoky crust; break up, toss 2 min.
5. High: stir in miso sauce 1 min; fold in egg, scramble 1 min; finish: butter, bacon, garlic, sesame, crispy garlic.
Swaps: pancetta for bacon; king oyster mushrooms for shiitake.
Tips: Pressing builds smoky crust, keeps grains separate. Day-old rice fries dry, never clumpy. Sauce after crust forms prevents soggy steaming."""

assert 1 <= len(RECIPE) <= 1000
Path("/output/entry.txt").write_text(RECIPE, encoding="utf-8")
