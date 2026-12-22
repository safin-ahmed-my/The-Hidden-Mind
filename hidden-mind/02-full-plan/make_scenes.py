import json
S="the man in the mustard yellow shirt from image 1 (Safin)"; K="the man in the dark teal jacket from image 2 (Kabir)"
# id, start sentence, refs, scene
D=[
("talk",0,"SK",f"golden hour in a cosy cafe, {S} excitedly points at an open red notebook on the table, {K} beside him leans in with a sly half smile"),
("shock",1,"SK",f"sunny street with office buildings, {S} frozen in shock with open mouth in the foreground, behind him a plain bright blue van with no logo and {K} smiling proudly next to it"),
("repair",5,"S",f"inside a small phone repair shop, {S} looks tired while repairing an opened phone at a workbench, behind him an older boss with grey moustache and purple shirt happily counts money"),
("night",8,"S",f"night, small bedroom with moon in the window and warm desk lamp, {S} writes in a red notebook at a wooden desk with a hopeful smile"),
("dream",10,"S",f"dreamy golden glow, {S} hands a repaired phone to a smiling grandmother at her front door, a plain orange van with no logo parked behind"),
("plan",14,"","close view from above of an open red notebook on a wooden desk with simple pencil sketches of a van, a phone and a small street map, tea cup, pencil and phone parts around it, warm lamp light"),
("excited",19,"S",f"lively evening market street with lanterns, {S} walks with a huge excited grin hugging a closed red notebook to his chest"),
("teashop",21,"SK",f"evening roadside tea shop with hanging lights, {S} sits smiling with a closed red notebook on the table, {K} sits opposite holding a glass of tea and raises one eyebrow with curiosity"),
("sly",27,"SK",f"evening tea shop, dramatic light, {K} studies an open red notebook with narrowed calculating eyes and a sly smile, chin on his hand, {S} talks happily in the background without noticing"),
("praise",33,"S",f"sunny neighbourhood street, cheerful South Asian neighbours and coworkers in colorful clothes clap around {S}, who stands proudly in the middle holding a red notebook"),
("crown",39,"S",f"{S} relaxes on a sofa at home with eyes closed and a blissful smile, a big glowing dream cloud above him shows him wearing a golden crown with confetti"),
("empty",41,"","a quiet empty city street at grey dawn, an old closed red notebook lies alone on a bench, fallen leaves, an empty parking space, melancholic mood"),
("van",45,"S",f"bright morning, seen from behind {S} standing on the pavement with a shoulder bag, across the road a shiny plain bright blue van with no logo is parked outside glass office buildings"),
("handshake",48,"SK",f"outside glass offices next to a plain bright blue van with no logo, {K} laughs and shakes hands with a businesswoman holding a phone, far behind them {S} watches sadly"),
("confront",50,"SK",f"on the street, {K} with crossed arms and a proud smirk faces {S}, who looks down hurt and heartbroken, long shadows, blue van behind"),
("rain",53,"S",f"dark room at home at night, heavy rain on the window, {S} sits on the floor against the bed with his head in his hands, sad blue light"),
("newbook",56,"S",f"night, warm lamp, {S} sits at a desk with a calm determined face, writing in a brand new green notebook, an old red notebook lies closed in an open drawer"),
("quiet",58,"S",f"daytime street, two curious neighbours lean in and ask questions, {S} answers with a small calm mysterious smile, a green notebook hidden under his arm"),
("ignore",61,"K",f"inside a messy blue van, {K} lazily leans back and turns away from a loudly ringing phone, outside the window an angry customer waves a broken phone"),
("promise",65,"S",f"bright office reception, {S} with a shoulder tool bag puts one hand on his heart and gives a sincere smile to a pleased office receptionist, a repaired phone on the counter"),
("bicycle",68,"S",f"early morning city street with golden light, {S} rides an old bicycle with a tool bag on his back, confident smile"),
("growth",71,"S",f"busy bright workshop, {S} leads a small happy team of three technicians repairing many phones, shelves with neat boxes"),
("year",73,"S",f"sunny street in front of a beautiful new small repair shop with a plain sign without letters, surprised friends stare with open mouths at {S}, who smiles humbly with hands in his pockets"),
("mind",76,"","side silhouette of a human head filled with glowing cyan and gold neural lines and stars, deep dark blue background, mysterious and beautiful"),
("early",78,"S",f"funny scene, {S} celebrates with a golden trophy and confetti while still standing at the start line of a running track, other runners are already running ahead"),
("care",83,"S",f"park bench at sunset, a kind friend in a green sweater puts a hand on the shoulder of {S} and listens warmly"),
("collect",87,"SK",f"{K} holds a big magnifying glass over a red notebook in the hands of {S} and secretly writes notes behind his back, playful suspicious mood, purple background light"),
("roots",92,"","a strong green tree with deep glowing golden roots under the ground on the left, a cut plastic plant without roots falling over in a pot on the right, cross section of the earth, symbolic"),
("mentor",97,"S",f"cosy courtyard, a wise elderly South Asian man with white beard and glasses gives honest advice to {S}, who listens carefully, two cups of tea"),
("map",102,"S",f"{S} calmly folds a large map and keeps it close to his chest with a wise gentle smile, a smiling crowd in the soft background, evening light"),
("peace",105,"SK",f"evening tea shop, {S} sits peacefully with a cup of tea and gives a small forgiving nod to {K}, who walks past outside looking down"),
("ask",109,"S",f"quiet evening street with warm lights, {S} looks directly at the viewer with a kind open smile and one hand reaching out as if asking a question"),
]
ST="Polished colorful 2D cartoon illustration in the exact same art style and character design as the reference images, clean outlines, big expressive eyes, vibrant rich colors, detailed background, cinematic lighting. Clear faces. No text, no letters, no logos. Scene: "
ST0="Polished colorful 2D cartoon illustration, clean outlines, vibrant rich colors, detailed, cinematic lighting. No text, no letters, no logos. Scene: "
out=[]
for i,s,r,p in D:
    if r=="K": p=p.replace("from image 2","from image 1")
    out.append(dict(id=i,start=s,refs=r,prompt=(ST if r else ST0)+p))
json.dump(out,open("scenes.json","w"),indent=1); print(len(out))
