# Vilda och Norrskenslyktan — En svensk barnbok skriven av NAISS Hemma-modeller

**Audit-Experiment · Apple Silicon MLX (`naiss-mini-hub`) · 2026-12-20 08:54 UTC**

## Abstract

This open experiment tests our strongest locally trained NAISS Swedish models (`naiss-se/hemma-gemma-4-12b-v0.8-flow`, `naiss-se/hemma-gemma-4-12b-v0.7`, and `naiss-se/hemma-prelude-9b-v0.4`) on collaborative long-form Swedish creative writing: authoring a complete 6-chapter Nordic children's book (*Vilda och Norrskenslyktan*, **1496 words**, mean **LIX 24.7**, **0** English-bleed chapters, **0** bureaucratic *kanslisvenska* slips) on a single 32 GB Apple Silicon Mac mini. Every chapter is explicitly attributed to the model that wrote it and paired with deterministic Swedish readability metrics and `naiss-se/sv-embed-saga-v2` semantic flow scores for transparent human auditing.

---

## 1. Per-Section Model Attribution & Quality Audit

| Kapitel | Modell (Exact HF ID) | Roll i berättelsen | Ord | LIX | TTR | Sem. flöde | Eng-bleed | Kansli |
|---|---|---|---:|---:|---:|---:|---|---:|
| Kap 1 | `naiss-se/hemma-gemma-4-12b-v0.8-flow` | Stämningsfull nordisk inledning (Flow-tränad prosa) | 251 | **23.9** | 0.58 | 0.511 | Nej | 0 |
| Kap 2 | `naiss-se/hemma-gemma-4-12b-v0.7` | Karaktärsmöte & lekfull dialog (Klarspråk & struktur) | 250 | **19.0** | 0.57 | 0.572 | Nej | 0 |
| Kap 3 | `naiss-se/hemma-prelude-9b-v0.4` | Äventyr & sinnesdetaljer (OpenEuroLLM Prelude 9B) | 276 | **28.3** | 0.57 | 0.508 | Nej | 0 |
| Kap 4 | `naiss-se/hemma-gemma-4-12b-v0.8-flow` | Gåta, värme & nordisk magi (Flow-tränad prosa) | 238 | **23.4** | 0.68 | 0.584 | Nej | 0 |
| Kap 5 | `naiss-se/hemma-gemma-4-12b-v0.7` | Känslomässig höjdpunkt & tydlig upplösning | 284 | **27.0** | 0.57 | 0.491 | Nej | 0 |
| Kap 6 | `naiss-se/hemma-gemma-4-12b-v0.8-flow` | Lugnt godnatt-slut (Flow-tränad prosa) | 197 | **26.8** | 0.66 | 0.547 | Nej | 0 |

![Figure 1: Chapter-by-Chapter Readability (LIX) and Semantic Flow](figures/fig1_main_results.png)

![Figure 2: Chapter Length, Lexical Diversity and Swedish Diacritic Density](figures/fig2_ablation.png)

---

## 2. Hela boken: *Vilda och Norrskenslyktan*

### Kapitel 1: Skogen som blev tyst och mörk

> **Skrivet av:** `naiss-se/hemma-gemma-4-12b-v0.8-flow` · *Roll:* Stämningsfull nordisk inledning (Flow-tränad prosa) · *Audit:* `251` ord · LIX `23.9` · Semantiskt flöde `0.511` · Engelska inslag: `0` · Kanslisvenska: `0`

I den djupa, mjukt luddiga Tallskogen, där tallarna står som gamla, tysta väktare, bor en liten räv som heter Vilda. Vilda har pälsen lika röd som en höstbär och en svans som ser ut att ha blivit penslad med mjölk. Hon bor i en röd stubbe som ligger gömd mellan stora rötter och mjukt mossa. Det är en skön plats att rulla sig i, men Vilda är inte en räv som bara vill ligga stilla. Hon vill veta varför bladen faller, hurför tallbarren doftar så gott och varför stjärnorna ser ut att blinka.

En kväll i november kom kylan in i skogen. Den kom som en sval fuktig handflata som lade sig över marken. Vilda satt på stubbens kant och kände hur den svala luften kittlade mot nosspetsen. Den var en av de kvällarna då skogen väntar på något.

Vilda tittade upp mot den stora kullen. Där uppe på toppen står den gamla Norrskenslyktan. Den är en magisk lampa som har lyser upp vinterstigen för alla djur, så att de kan hitta hem när snön faller. Men när Vilden tittade upp nu, kände hon en liten ryckning i ruffiga öronen. Ljuset var borta. Ljuset som brukar glittra som en stjärna i trädtopparna var helt släckt. Det var som om kullen hade blivit tystare och mörkare än någonsin förut.

Vilda rätte på ryggen. Hon drog in den kalla luften så att den rörde sig i hennes lilla bröstkorg.
– Tyst är det, viskade hon för sig själv.
Något var fel. Norrskenslyktan hade slocknat.

### Kapitel 2: Igelkotten Kotte och den blå halsduken

> **Skrivet av:** `naiss-se/hemma-gemma-4-12b-v0.7` · *Roll:* Karaktärsmöte & lekfull dialog (Klarspråk & struktur) · *Audit:* `250` ord · LIX `19.0` · Semantiskt flöde `0.572` · Engelska inslag: `0` · Kanslisvenska: `0`

Vilda sprang genom det mörka gräset. Hon rörde sig som en röd flamma som dansade mellan tallarna. Den kalla luften fick hennes små tassar att kännas lite pirriga. Hon var så snabb att hennes svans nästan rörde sig i förväg.

När hon kom fram till den lilla, runda havsölsan där Kotte bodde, var det helt tyst. Hon stannade framför en liten dörr som var gjord av en gammal ekkvist.
*Knack, knack, knack.*
– Kotte! Vakna! Det är Vilda!
Det svarade inget. Inget ljuste, inget rörde sig. Vilda knackade igen, lite hårdare.
– Kotte! Norrskenslyktan har slocknat!

En liten röst gnisslade inifrån.
– Men då är det ju helt mörkt?
Det var Kotte. Han kom ut med en rynkig nos och en luden rulle i magen. Han såg ut som en liten, grå boll som hade blivit för lång på halsen. Han bar en blå ullhalsduk som var så lång att den nästan rörde vid hans bakfötter.

– Det är helt mörkt, sa Vilda och sänkte huvudet.
Kotte sög in luften så att det lät som en liten flöjt.
– Då måste vi göra något, sa han och rörde vid sin lilla väska.
Han packade snabbt ner två små pepparkakor och en termos med varm blåbärssoppa.
– Vi måste gå till Alva på det gamla vattentornet. Hon är klok, och hon kan säkert förklara varför ljuset dog.
– Hur ska vi hitta vägen?
– Med min tur, sa Kotte och pekade på sin lilla väska. Och med din snabba rävlystna rörlighet!

Vilda nickade bestämt. Hon var redo att gå.

### Kapitel 3: Över den sjungande isbron

> **Skrivet av:** `naiss-se/hemma-prelude-9b-v0.4` · *Roll:* Äventyr & sinnesdetaljer (OpenEuroLLM Prelude 9B) · *Audit:* `276` ord · LIX `28.3` · Semantiskt flöde `0.508` · Engelska inslag: `0` · Kanslisvenska: `0`

När Vilda och Kotte gick ut från den lilla, runda havsölsan, lade sig den kalla luften som en filt över skogen. De tittade upp mot den mörka himlen och såg hur vinterstjärnorna blinkade ovanför dem, som om de ville säga: "Var försiktiga."

Långt bort såg de det gamla vattentornet. Det stod högt där uppe på kullen, med en ståtlig, grå klocka som ringde för länge sen och väntade på någon som skulle höra den igen.

Men först måste de korsa bäcken. Det var en smal bro av knarrande vinteris, så tunn och tyst att man inte ens vågade gå över om man inte var väldigt försiktig.

Kotte började gå försiktigt, med sin lilla, grå rulle i magen. Han såg ut som en liten boll som höll på att välta. Då grep Vilda tag om hans blå ullhalsduk med sina små tassar och drog försiktigt.

– Se nu, sa hon, och tittade på Kottes svans som rörde sig nervöst i luften.
– Jag drar, du går långsamt, och om du tappar balansen, så håller vi i varandra!

Så började de gå. Isen sjöng under deras tassar som en liten flöjt i mörkret.

Vilda drog, och Kotte rörde sig långsamt som en gammal, skosnöre som sakta rullar ut. Det var spännande och lite läskigt, men de hjälptes åt och gick tillsammans.

När de kom fram till andra sidan, stannade Kotte och drog i sin blå ullhalsduk.

– Det var nära, sa han.
– Det var det, svarade Vilda och log mot sin vän.
– Nu ska vi bara fortsätta, så ska vi snart vara framme.

Och så gick de vidare mot det gamla vattentornet, där Alva väntade med sin klokhet och sin blåbärssoppa.

### Kapitel 4: Ugglan Alva och de tre gnistorna

> **Skrivet av:** `naiss-se/hemma-gemma-4-12b-v0.8-flow` · *Roll:* Gåta, värme & nordisk magi (Flow-tränad prosa) · *Audit:* `238` ord · LIX `23.4` · Semantiskt flöde `0.584` · Engelska inslag: `0` · Kanslisvenska: `0`

Vindarna piskade över kullen och fick de glesa granarna att bocka sig i en dans. Vilda och Kotte klättrade uppför den branta stigen. Det var en tröttsam väg, men Vilda lät sin rävlysta rörlighet bära dem uppåt. Kotte klev lite tveksamt, men han höll i sin blå halsduk och fortsatte att rulla framåt som en liten, grå rulle.

Till slut stod de där. Det gamla vattentornet sträckte sig mot stjärnorna som en jättelik svanhals. Högst uppe i en lummig lönn på en av avsatserna satt en stor uggla med runda ögon och en näbb som såg ut som att den hade sett många vinterkvällar. Det var Alva.

– Ni kom fram! sa Alva med en röst så mjuk som en sammetspäls. Kom in och sitta här i värmen.

Inne i tornet lyste ett ljummet ljus från en liten lykta. Det luktade av torrt gräs och trygghet. Alva räckte dem varje ena en liten kopp med varm blåbärssoppa.

– Varför har Norrskenslyktan slocknat? frågade Vilda och sög in den goda doften.
Alva rynkade sina stora ögon.
– Den slocknar alltid när något saknas, sa ugglan med ett litet leende. Du ser, lyktan drivs inte av olja eller eld. Den drivs av tre saker som djuren delar med varandra i vintermörkret: Mod, värme och ett gott skratt.
Kotte tuggade lite på en liten bit bröd.
– Men hur får vi tillbaka dem?
– Det är enkelt, sa Alva. Man behöver bara vara en bra vän.

### Kapitel 5: När Norrskenslyktan vaknar igen

> **Skrivet av:** `naiss-se/hemma-gemma-4-12b-v0.7` · *Roll:* Känslomässig höjdpunkt & tydlig upplösning · *Audit:* `284` ord · LIX `27.0` · Semantiskt flöde `0.491` · Engelska inslag: `0` · Kanslisvenska: `0`

Vilda och Kotte satt på en liten träpall i lönnen och drack upp de sista dropparna av den varma blåbärssoppan. Det smakade både sött och lite syrligt, precis som en god vinterkväll. Alva lade ut ett fat med små, små pepparkakor. De var formade som stjärnor och runda hjärtan.

– Nu måste vi gå, sa Alva och sträckte på sina vingar. Norrskenslyckan väntar på sin glöd.

De lämnade den varma lönnan och tittade ut över kullen. Långt borta, där tallarna stod tätt som gamla trötta soldater, stod den stora lyktan. Den var sömngången och grå i mörkret. Det var som om den höll på att glömma bort hur man lyste.

Vilda och Kotte, och till och med den tålmodiga ugglan Alva, bar ut i den kalla snön. Det var en lång väg, men Vilda kände sig stark. Hon tänkte på hur Alva sa att man måste vara en bra vän.

Plötsligt kom en liten snöflinga, lite större än de andra, och flög nästan som en liten fågel. Den fastnade i Kottes blåa ullhalsduk och drog den så att han snurrade runt som en liten vindkvarn.

– Oj! utropade Kotte.

Vilda skrattade så att det lät som små klockor. Kotte tittade på sin snurrande halsduk och började också skratta så att hans lilla rulle i magen hoppade. Det var ett stort, plötsligt skratt som fyllde luften.

I samma sekund hände något magiskt. Längst uppe på lyktan började en liten gnista att dansa. Det var ett grönt och gyllene sken som spred sig som en varm våg. Det blev ljusare och ljusare, och plötsligt lyste hela Tallskogen upp. Ljuset var så mjukt att det kändes som en kram. Det var Mod, Värme och ett gott skratt som återväntes.

### Kapitel 6: Hemma under stjärnorna

> **Skrivet av:** `naiss-se/hemma-gemma-4-12b-v0.8-flow` · *Roll:* Lugnt godnatt-slut (Flow-tränad prosa) · *Audit:* `197` ord · LIX `26.8` · Semantiskt flöde `0.547` · Engelska inslag: `0` · Kanslisvenska: `0`

När ljuset från Norrskenslyktan fyllde tallskogen och lät alla träd skälva av värme, kände Vilda hur en mjuk frid lade sig över henne. Det var som att hela världen tog ett djupt, tryggt andetag.

– Vi lyckades, viskade hon till Kotte.

Kotte nickade så att hans lilla rulle i magen rullade en sista gång. Han såg på den lysande lyktan och sedan på den storae rödaste stubben i skogen. Det var dags att gå hem.

De vandrade genom den snöklädda skogen, där lyckans sken lyste upp varje tallkvist. Vilda sg Kotte fram till hans lilla lövbo. Det låg gömt under ett stort, gammalt lönnblad som hade blivit mjukt som en säng. Kotte rullade in i sin lilla bädd, rätte på sin blå halsduk och lade sig ner.

Vilda tassar tillbaka mot sin egen röda stubbe. Hon lade sig ner och lät den svala snön smeka sina öron. Hon lyssnade på vinden som vävde mönster i tallkronorna. Det var en vacker natt. Allt var som det skulle vara. Med ett sista utandag som bar på minnet av Alvas soppa och den lysande lyktan, somnade Vilda. I drömmen dansade hon med stjärnorna, och över skogen vakade Norrskenslyckan, varm och trygg.


---

## 3. Reproducibility & Audit Notes

- **Hardware:** Apple Silicon Mac mini (32 GB Unified Memory), running locally via `naiss-mini-hub` (`MLX` 4-bit).
- **Continuity Protocol:** Each chapter received the preceding two chapters verbatim so character names (*Vilda*, *Kotte*, *Alva*), props (*den blå ullhalsduken*, *blåbärssoppa*, *pepparkakor*, *Norrskenslyktan*), and tone stayed coherent across model handoffs.
- **Automated Readability Target:** Swedish children's read-aloud prose typically targets **LIX 20–32** (short-to-medium sentences, concrete everyday vocabulary, zero *kanslisvenska*, zero English bleed).
