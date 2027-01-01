/* Fazės, iššūkiai, grožis, šeimos planavimas, gėlės, erdvė dviem */
const PHASES = {
m:{t:"Menstruacija",sh:"Mėnesinės",hu:"Kūnas daro generalinį remontą. Tu – užsakovė ant sofos, turinti teisę reikalauti arbatos.",
 ex:"Estrogenų ir progesterono kiekis sumažėjęs, gimdos gleivinė pasišalina. Tuo pat metu kiaušidėse jau pamažu pradeda bręsti nauji folikulai.",
 ph:"Mėšlungiškas pilvo ar nugaros skausmas, nuovargis, galvos skausmas, palaidesni viduriai.",em:"Kai kurios moterys jaučia palengvėjimą, kitos nori tylos ir pledo. Abu variantai geri.",
 en:"Energijos gali būti mažiau, miegą gali trikdyti skausmas. Eik miegoti anksčiau, jei gali.",ca:"Šildyklė, patogūs drabužiai, lėtas pasivaikščiojimas, mažiau įsipareigojimų.",
 nu:"Verta nepamiršti geležies turinčio maisto: ankštinių, žuvies, liesos mėsos, žalių daržovių. Vitaminas C padeda geležį pasisavinti."},
f:{t:"Folikulinė fazė",sh:"Folikulinė",hu:"Staiga nori pertvarkyti spintą, gyvenimą ir galbūt kirpčius. Dėl kirpčių palauk iki rytojaus.",
 ex:"Prasideda pirmąją mėnesinių dieną ir tęsiasi iki ovuliacijos. Folikulas auga, estrogenų daugėja, gimdos gleivinė vėl storėja. Programėlėje šią dalį rodome po mėnesinių.",
 ph:"Dažnai mažiau skausmų, oda gali atrodyti ramesnė, išskyrų iš pradžių mažai.",em:"Dalis moterų jaučiasi žvalesnės ir smalsesnės. Jei ne – su tavimi viskas gerai.",
 en:"Gali būti lengviau judėti ir susikaupti, miegas neretai ramesnis.",ca:"Geras metas naujam pomėgiui, susitikimui ar treniruotei, jei to nori.",
 nu:"Įprasta įvairi mityba: pilno grūdo produktai, daržovės, baltymai. Specialios „folikulinės dietos“ mokslas nepatvirtina."},
o:{t:"Ovuliacija",sh:"Ovuliacija",hu:"Kiaušialąstė išeina į pasaulį maždaug parai. Trumpiausios atostogos istorijoje.",
 ex:"LH hormono šuolis paskatina kiaušidę išleisti kiaušialąstę. Čia rodoma diena yra tik apytikslis skaičiavimas pagal kalendorių.",
 ph:"Skaidrios, tąsios išskyros, kartais trumpas vienos pusės pilvo dūris, jautresnės krūtys.",em:"Kai kurios jaučia didesnį potraukį ar pasitikėjimą savimi, kitos nepastebi nieko.",
 en:"Energija dažnai gera. Po ovuliacijos kūno temperatūra truputį pakyla.",ca:"Gerk vandens, judėk taip, kaip patinka, rinkis veiklą su žmonėmis arba be jų.",
 nu:"Nieko ypatingo nereikia. Daržovės, skaidulos, geri riebalai ir maistas, kuris džiugina."},
l:{t:"Liutealinė fazė",sh:"Liutealinė",hu:"Pledas – nacionalinė vėliava. Užkandžiai – konstitucinė teisė.",
 ex:"Vyrauja progesteronas. Jei nėštumo nėra, fazės pabaigoje hormonų sumažėja ir ciklas prasideda iš naujo.",
 ph:"Pilvo pūtimas, krūtų jautrumas, spuogeliai, galvos skausmas, didesnis alkis.",em:"Gali būti daugiau jautrumo ar irzlumo, ypač paskutinėmis dienomis.",
 en:"Gali norėtis lėčiau ir ilgiau miegoti. Kai kurioms prieš mėnesines miegas pablogėja.",ca:"Palik kalendoriuje tuščių vietų, sumažink triukšmą, pasakyk artimiems, ko reikia.",
 nu:"Reguliarūs valgiai ir skaidulos gali padėti jaustis pastoviau. Norisi šokolado? Suvalgyk šokolado."}
};
const MOODS = {
 puiki:["Puikiai","#ffc64d"],linksma:["Linksma","#ff8d6b"],rami:["Rami","#8ecfc0"],svajinga:["Svajinga","#ff9fdc"],nustebusi:["Nustebusi","#ffd84d"],pavargusi:["Pavargusi","#a9b4d6"],jautri:["Jautri","#c6a4ec"],pikta:["Pikta","#e4573f"]
};
const MOODTXT = {
 puiki:"Gera diena. Įsidėk ją į kišenę, pravers trečiadieniui.",linksma:"Juokas galioja be recepto. Dalykis, jei norisi.",svajinga:"Galva debesyse, kojos šlepetėse. Tobula pusiausvyra.",nustebusi:"Gyvenimas vėl nustebino. Pirma arbata, tada išvados.",rami:"Ramybė tau tinka. Kaip ir ta megztinė, kurią vis dėvi.",
 pavargusi:"Šiandien darom mažiau. Tai ne tinginystė, tai energijos biudžetas.",jautri:"Jautri diena. Būk prie savęs švelnesnė, o reklamų su šuniukais nežiūrėk.",pikta:"Pyktis turi priežastį. Pirma vanduo ir oras, paskui laiškas. Ne atvirkščiai."
};
const SYMPT = ["Pilvo skausmas","Nugaros skausmas","Galvos skausmas","Pilvo pūtimas","Jautrios krūtys","Pykinimas","Dirglumas","Nerimas","Verksmingumas","Didesnis apetitas","Spuogeliai","Riebūs plaukai","Karščio bangos","Prasta koncentracija"];
const TIPS = {
 any:["Išgerk stiklinę vandens dabar, kol prisimeni.","Dešimt minučių lauke. Telefonas gali likti kišenėje.","Šiandien valgyk prie stalo, ne prie kompiuterio.","Atidaryk langą penkioms minutėms.","Parašyk žmogui, kurio pasiilgai.","Eik miegoti pusvalandžiu anksčiau.","Nuleisk pečius. Dar truputį."],
 m:["Šildyklė, arbata ir teisė atšaukti vieną planą.","Lėtas pasivaikščiojimas kartais mažina mėšlungį. Kartais jį mažina ir sofa.","Vakarienei tinka lęšiai ar špinatai su citrina: geležis ir vitaminas C."],
 f:["Pabandyk vieną naują dalyką, kad ir naują kelią namo.","Gera diena jėgos pratimams, jei kūnas sako „taip“.","Susiplanuok ką nors smagaus savaitės pabaigai."],
 o:["Pakviesk draugę kavos.","Pasileisk mėgstamą dainą ir pajudėk iki jos pabaigos.","Pagirk save garsiai. Kaimynai pripras."],
 l:["Palik vakarą be planų.","Pasiruošk užkandžių, kad alkis netaptų pykčiu.","Užsirašyk tris darbus, o tada vieną išbrauk iš karto."]
};
const FACTS = ["Mėnesinių pradžia, o ne pabaiga, laikoma pirmąja ciklo diena.","Ovuliacija dažniausiai įvyksta 10–16 dienų iki kitų mėnesinių, todėl ne visada keturioliktą dieną.","Įprastas suaugusios moters ciklas gali trukti nuo 21 iki 35 dienų.","Makštis valosi pati. Prausti reikia tik išorę.","Endometriozę turi apie 10 % reprodukcinio amžiaus moterų visame pasaulyje.","Iki 70 % moterų, turinčių policistinių kiaušidžių sindromą, apie jį nežino.","Išskyros per ciklą keičiasi: apie ovuliaciją jos tampa skaidrios ir tąsios.","Menopauze laikoma tada, kai 12 mėnesių iš eilės nebuvo mėnesinių.","PSO sako paprastai: bet koks judėjimas geriau nei jokio.","Lietuvoje mamografija pagal programą atliekama 45–74 metų moterims kas dvejus metus.","Gimdos kaklelio vėžio prevencijos programa Lietuvoje skirta 25–59 metų moterims.","Kraujavimas po menopauzės visada yra priežastis kreiptis į gydytoją.","Viena krūtis dažniausiai šiek tiek didesnė už kitą. Tai normalu.","Nevaisingumo priežastis gali būti moters, vyro arba abiejų pusėje."];
const CHALL = ["Išgerk vandens dar prieš kavą","Penkios minutės tempimo","Vienas nuoširdus komplimentas sau","Dešimt minučių be telefono","Suvalgyk vaisių arba daržovę, kuri tau patinka","Pasivaikščiok aplink namą","Patepk rankas kremu ir nieko neskubėk","Pakeisk pagalvės užvalkalą","Paklausyk vienos dainos užsimerkusi","Pasakyk „ne“ vienam nebūtinam dalykui","Paskambink žmogui, su kuriuo gera juoktis","Užsirašyk tris geras dienos smulkmenas","Išvėdink miegamąjį","Išvalyk rankinę nuo čekių","Šilta kojų vonelė","Apsauga nuo saulės, net jei debesuota","Suvalgyk pietus lėtai","Padaryk dešimt pritūpimų","Perskaityk penkis knygos puslapius","Išimk vieną drabužį, kuris tau nebepatinka","Pasidaryk arbatos gerajame puodelyje","Atsigulk 30 minučių anksčiau","Penki lėti iškvėpimai","Pasižiūrėk į dangų vieną minutę"];
const BEAUTY = [
{t:"Odos priežiūra",i:"drop",p:"Trys žingsniai yra pakankamai. Dešimt yra pomėgis.",li:["Ryte: vanduo arba švelnus prausiklis, drėkiklis, SPF 30+.","Vakare: nuplauk makiažą ir apsaugą nuo saulės, tada drėkiklis.","Vienas aktyvus ingredientas vienu metu. Odai irgi reikia susipažinti.","Naują kremą pirma išbandyk ant mažo plotelio.","Skausminga aknė, bėrimas ar kintantis apgamas: pas dermatologą."]},
{t:"Plaukai",i:"wave",p:"Tavo plaukai neprivalo atrodyti kaip reklamoje. Reklamoje pučia ventiliatorius.",li:["Šampūnu plauk galvos odą, kondicionieriumi tepk ilgį.","Plauk tiek dažnai, kiek reikia tavo galvos odai. Vieno skaičiaus nėra.","Prieš karštus prietaisus naudok apsaugą.","Šlapius plaukus šukuok nuo galiukų aukštyn.","Staigus slinkimas trunka mėnesius? Pasitark su gydytoju."]},
{t:"Asmens higiena",i:"leaf",p:"Švaru nereiškia sterilu.",li:["Intymią zoną prausk tik iš išorės, be kvapiklių.","Po sporto kuo greičiau persivilk sausais drabužiais.","Kosmetikos teptukus plauk reguliariai.","Tušas po maždaug trijų–šešių mėnesių nusipelnė pensijos.","Dantys du kartus per dieną, tarpdančiai kartą."]},
{t:"Atsipalaidavimas",i:"moon",p:"Poilsio nereikia užsidirbti.",li:["4 sekundės įkvėpti, 6 iškvėpti, kartoti penkias minutes.","Šiltas dušas pritemdytoje šviesoje.","Įtempk ir atpalaiduok raumenis nuo pėdų iki kaktos.","Audioknyga ir jokio antro ekrano.","Rankų darbas: megzti, piešti, lipdyti koldūnus."]},
{t:"Mityba",i:"apple",p:"Maistas neturi moralės. Turi skonį.",li:["Prie kiekvieno valgio bandyk pridėti daržovių arba vaisių.","Baltymai: kiaušiniai, varškė, žuvis, ankštiniai, mėsa.","Užkandis rankinėje saugo pasaulio taiką.","Žuvis porą kartų per savaitę.","Papildus rinkis tik žinodama, kam jų reikia."]},
{t:"Vanduo",i:"glass",p:"Troškulys ir šlapimo spalva pasako daugiau nei bet kokia taisyklė.",li:["Turėk vandens ten, kur leidi dieną.","Karštą dieną ir sportuojant gerk daugiau.","Arbata, sriuba ir vaisiai irgi prisideda.","Nepatinka vanduo? Įmesk citrinos ar uogų.","Jei gydytojas ribojo skysčius dėl širdies ar inkstų, klausyk gydytojo."]},
{t:"Judėjimas",i:"sun",p:"Šokti virtuvėje – oficiali treniruotė.",li:["Siek apie 150 minučių per savaitę, bet pradėk nuo tiek, kiek išeina.","Jėgos pratimai du kartus per savaitę.","Kas valandą atsistok ir pasiražyk.","Po ligos ar gimdymo grįžk palaipsniui.","Judėk, nes gera, o ne kaip bausmę už pyragą."]},
{t:"Miego įpročiai",i:"star",p:"Geriausia naktinė kaukė vadinasi „aštuonios valandos“.",li:["Kelkis panašiu metu.","Kofeiną palik pirmai dienos pusei.","Telefoną krauk ne ant pagalvės.","Vėsus kambarys, šiltos kojos.","Paskutinis pusvalandis – be darbo laiškų."]}
];
const FAMILY = [
{t:"Ovuliacijos spėjimas ir patvirtinimas",p:"Kalendorius spėja. LH testas parodo hormono šuolį, kuris dažnai būna prieš ovuliaciją. Temperatūra pakyla jau po jos. Tik medicininiai tyrimai, pavyzdžiui, echoskopija ar progesterono kiekis tinkamu metu, gali ovuliaciją patvirtinti."},
{t:"Nėštumo testas",p:"Patikimiausia jį daryti nuo pirmos vėluojančių mėnesinių dienos. Jei nežinai, kada jos turėjo prasidėti, palauk bent 21 dieną po nesaugių santykių. Per anksti atliktas testas gali būti neigiamas, nors nėštumas yra: pakartok po kelių dienų. Testas teigiamas? Susitark dėl vizito. Stiprus vienos pusės pilvo ar peties skausmas, alpimas ar kraujavimas esant nėštumui yra skubi pagalba: 112."},
{t:"Prieš pradedant bandyti",p:"400 mikrogramų folio rūgšties per dieną daugumai moterų, geriausia apie tris mėnesius prieš pastojant ir iki 12-os nėštumo savaitės. Kai kurioms reikia didesnės, gydytojo skiriamos dozės. Aptark vaistus, lėtines ligas, skiepus. Atsisakykite rūkymo, ribokite alkoholį."},
{t:"Kada ieškoti pagalbos",p:"Jei nepastojate per metus reguliarių nesaugių santykių. Jei tau 36 ar daugiau, ciklas labai nereguliarus arba yra žinomų ligų, kreipkis anksčiau. Tiriami abu partneriai."}
];
const DOCQ = ["Ar mano vartojami vaistai tinka planuojant nėštumą?","Kokios folio rūgšties dozės man reikia?","Kokius skiepus verta atnaujinti?","Ar mano ciklas leidžia tikėtis reguliarios ovuliacijos?","Kokius tyrimus siūlote mums abiem?","Ar mano lėtinė liga gali paveikti nėštumą?","Kada grįžti, jei nepavyks pastoti?","Kokia kontracepcija tinka, jei dar norime palaukti?"];
const FLOWERS = ["Lelija","Kamelija","Rožė","Žibutė","Bijūnas","Magnolija","Jurginas","Orchidėja","Oranžinė rožė","Tulpė","Plukė","Amarilis","Mėnulio varpelis","Žvaigždžių lelija","Vaivorykštės ramunė","Paparčio žiedas","Krištolo rožė","Fėjų pūkas","Širduolė","Auksinė saulėgrąža"];
const PETS = [["d","Diuka sako: tu esi nuostabi!"],["c","Ryžė sako: dėžė mažesnė, bet telpu. Imk pavyzdį."],["d","Diuka siūlo pasivaikščioti. Ryžė siūlo pasnausti. Abi idėjos geros."],["c","Ryžė nuteisė tavo pirmadienį. Bausmė: pledas."],["d","Diuka džiaugiasi, kad grįžai. Net jei buvai tik virtuvėje."],["c","Ryžė žiūri kritiškai. Tai reiškia, kad myli."],["d","Diuka patikrino: šiandien tu dar gražesnė."],["c","Ryžė sako „ne“ be jokių paaiškinimų. Pasimokyk."],["d","Diuka kažkur pametė kamuoliuką, bet ne optimizmą."],["c","Ryžė murkia. Tai galioja kaip gydytojos nurodymas ilsėtis."],["d","Uodega vizga savaime. Tai tavo nuopelnas."],["c","Ryžė atsigulė ant tavo planų. Planai atšaukti."]];
const PETMOOD = { puiki: ["d","d-dziaug","Diuka jau šoka iš džiaugsmo!"], linksma: ["d","d-juok","Diuka juokiasi kartu. Uodega irgi."], rami: ["c","c-murkia","Ryžė murkia tuo pačiu ritmu."], svajinga: ["c","c-34","Ryžė svajoja apie tą patį. Arba apie vištieną."], nustebusi: ["d","d-klaus","Diuka pakreipė galvą. Pasakok viską!"], pavargusi: ["c","c-miega","Ryžė atsigulė šalia. Šiandien galima nieko."], jautri: ["c","c-murkia","Ryžė prisiglaudė ir niekur neis."], pikta: ["d","d-letena","Diuka duoda leteną. Pyk, kiek reikia."] };
const VIEWS2 = [["v-pilis","Šiandien tu – pilies šeimininkė. Drakonas laisvas iki vakaro."],["v-saulelydis","Diena gali baigtis gražiai, net jei prasidėjo keistai."],["v-sodas","Sėsk mintyse į pavėsinę. Niekas čia neklausia, kas vakarienei."],["v-vonia","Vonia, žvakės ir užrakintos durys. Svajonė su putomis."],["v-naktis","Žvaigždės irgi šviečia tik tada, kai tamsu."],["v-miegamasis","Lova paklota. Tai jau prabanga."]];
const ACH = [
 ["pirma","Pirmas žiedas","Pirmą kartą pasižymėjai savijautą",s=>s.days>=1],["sav","Septynios dienos sau","Septynios dienos su įrašu. Nebūtinai iš eilės.",s=>s.days>=7],["men","Mėnuo su savimi","30 dienų su įrašu",s=>s.days>=30],
 ["skait","Smalsuolė","Perskaityti 3 straipsniai",s=>s.read>=3],["skait2","Vaikščiojanti enciklopedija","Perskaityta 15 straipsnių",s=>s.read>=15],["vis","Žinių karalienė","Perskaityti visi straipsniai",s=>s.read>=ARTICLES.length],
 ["cik","Ritmo pažinėja","Pažymėtos 3 mėnesinių pradžios",s=>s.per>=3],["iss","Iššūkis priimtas","Įvykdyti 5 dienos iššūkiai",s=>s.ch>=5],["iss2","Rūpestis savimi – hobis","Įvykdyta 20 iššūkių",s=>s.ch>=20],
 ["juok","Juoko kolekcininkė","Išsaugoti 5 juokai",s=>s.fav>=5],["sod","Sodininkė","Sode žydi 10 gėlių",s=>s.fl>=10],["rut","Savo taisyklės","Sukūrei savo rutiną",s=>s.rut>=1]
];
/* Erdvė dviem: 18+. Tekstai santūrūs, vaizdai simboliniai. */
const POSES = [
{t:"Du šaukšteliai",i:"spoon",hu:"Mažiausiai pastangų, daugiausia šilumos. Antklodės pusė, deja, vis tiek ginčytina.",st:["Abu atsigulkite ant šono, veidais į tą pačią pusę.","Partneris priglunda iš nugaros.","Truputį sulenkite kelius ir raskite patogų kampą.","Judėkite lėtai, prireikus padėkite pagalvę tarp kelių."],co:"Tinka, kai pavargote, skauda nugarą ar esi nėščia ir gydytojas santykių neuždraudė."},
{t:"Klasika",i:"sun",hu:"Senas geras receptas. Močiučių komentarų neprašysim.",st:["Ji guli ant nugaros, partneris viršuje, remiasi rankomis.","Po klubais galima pakišti nedidelę pagalvę.","Kelius sulenkite tiek, kiek patogu.","Žiūrėkite vienas į kitą ir klauskite, ar gera."],co:"Partneris neturi remtis visu svoriu. Jei skauda klubus, padėkite pagalvių po keliais."},
{t:"Karalienė soste",i:"crown",hu:"Ji nustato tempą. Kaip ir namuose, tik dabar oficialiai.",st:["Partneris guli ant nugaros.","Ji atsisėda viršuje, kelius padeda iš abiejų pusių.","Rankomis remiasi į krūtinę ar lovą.","Tempą ir gylį renkasi ji."],co:"Pagalvėlė po keliais. Pavargai – pasilenk į priekį arba keiskite pozą."},
{t:"Lotosas",i:"lotus",hu:"Skamba kaip joga, bet niekas neprivalo tylėti.",st:["Partneris atsisėda, kojas laisvai sukryžiuoja.","Ji sėda ant kelių veidu į jį ir apkabina.","Kojos aplink nugarą arba ant lovos.","Linguokite lėtai, kvėpuokite kartu."],co:"Nugarą atremkite į galvūgalį. Kojos nesilanksto? Sėskite ant lovos krašto."},
{t:"Lovos kraštas",i:"moon",hu:"Baldas pagaliau dirba viršvalandžius.",st:["Ji guli skersai lovos, klubai arti krašto.","Partneris stovi arba klūpo priešais.","Pasirinkite aukštį, kad niekam nereikėtų stovėti ant pirštų galų.","Kojas remkite į lovą arba į partnerį."],co:"Po klubais pagalvė, ant grindų kilimėlis. Kojinės slysta!"},
{t:"Žirklės",i:"cross",hu:"Reikia truputį geometrijos. Matlankis nebūtinas.",st:["Abu gulite ant šono, veidais vienas į kitą arba kampu.","Supinkite kojas taip, kad niekas nebūtų prispaustas.","Lėtai priartėkite.","Jei susipainiojote, pasijuokite ir pradėkite iš naujo."],co:"Mažas gylis, todėl gali tikti, kai norisi švelnumo."},
{t:"Atrama į pagalves",i:"cloud",hu:"Visos lovos pagalvės pagaliau turi prasmę.",st:["Ji gula ant pilvo, po klubais kelios pagalvės.","Partneris priglunda iš nugaros, svorį laiko rankomis.","Kojos gali būti kartu arba truputį praskestos.","Dažnai klauskite, ar patogu."],co:"Gylis gali būti didesnis. Jei nemalonu, sustokite ir keiskite kampą."},
{t:"Ant kelių",i:"mount",hu:"Kelių sąnariai prašo minkštesnio čiužinio ir pagarbos.",st:["Ji remiasi keliais ir delnais ar dilbiais.","Partneris klūpo už nugaros.","Pradėkite lėtai, gylį renkasi ji.","Nugarą laikykite patogiai, ne kaip baleto egzamine."],co:"Po keliais antklodė, po krūtine pagalvė. Skauda – sustokite."},
{t:"Kėdė dviem",i:"chair",hu:"Pirma patikrinkite kėdę. Rimtai.",st:["Partneris sėdi ant tvirtos kėdės be ratukų.","Ji sėda ant kelių veidu į jį arba nugara.","Pėdos remiasi į grindis.","Judėkite nedideliu ritmu."],co:"Tinka, jei sunku klūpėti. Kėdė turi būti stabili."},
{t:"Veidas į veidą ant šono",i:"heart",hu:"Artumas toks, kad matosi, kas valgė česnaką.",st:["Atsigulkite ant šono veidais vienas į kitą.","Ji uždeda koją ant partnerio klubo.","Prisitraukite tiek, kiek patogu.","Bučiniai ir pokalbiai laukiami."],co:"Pagalvė po galva ir po viršutine koja. Ramu, lėta, švelnu."},
{t:"Skliautas",i:"arch",hu:"Šiek tiek architektūros, bet be statybos leidimo.",st:["Ji guli ant nugaros, kelius sulenkia, pėdas remia į lovą.","Pakelia klubus, po jais tvirta pagalvė.","Partneris klūpo tarp kelių.","Ilsėkitės, kai pavargsta kojos."],co:"Laikykite klubus ant pagalvės, ne vien raumenimis. Skauda nugarą – rinkitės kitą."},
{t:"Tinginių sekmadienis",i:"cup",hu:"Mažiau akrobatikos, daugiau komforto. Cirko bilieto pirkti nereikės.",st:["Ji guli ant nugaros, partneris ant šono šalia.","Jos kojos permestos per partnerio klubus.","Rankos lieka laisvos glamonėms.","Tempas toks, kad po to dar norėtųsi blynų."],co:"Vienas patogiausių variantų, kai norisi mažai įtampos nugarai ir keliams."},
{t:"Tik apkabinimas",i:"wave",hu:"Ir tai skaitosi. Kartais tai net pats geriausias vakaras.",st:["Atsigulkite arba atsisėskite, kaip patogu.","Apsikabinkite bent minutę ir kvėpuokite lėtai.","Pasakykite po vieną dalyką, už kurį esate dėkingi.","Tęsti neprivaloma."],co:"Kai pavargote, skauda ar tiesiog norisi artumo be sekso."},
{t:"Masažo vakaras",i:"drop",hu:"Pirma pečiai. Paskui pečiai. Ir dar truputį pečiai.",st:["Sušildykite kambarį ir rankas.","Aliejumi masažuokite pečius, nugarą, pėdas.","Klauskite: stipriau, švelniau, kitur?","Pasikeiskite vietomis."],co:"Masažinis aliejus gali pažeisti latekso prezervatyvus, todėl jiems rinkitės vandens ar silikono pagrindo lubrikantą."}
];
/* 30 juokingų scenų: img/k1.webp – img/k30.webp */
const KAMA30 = `Sulūžęs flamingas|Teorijoje – grakštus paukštis. Praktikoje – du išsigandę garniai ant čiužinio spyruoklių.
Žmogaus mazgas|Klausimas ne „ar patogu“, o „kieno čia koja?“
Jogos čempionai|Žemyn žiūrintis šuo. Po juo – žemyn žiūrintis vyras. „Krak“ į programą neįėjo.
Paskutinis bandymas|Ji dar skaito instrukciją. Jis jau miega 47 puslapiais toliau.
Apverstas pasaulis|Kraujas subėgo į galvą, bet išminties nuo to nepadaugėjo.
Baldų testuotojai|Fotelis egzaminą išlaikė. Lempa – ne.
Akrobatika be pasiruošimo|Jis sakė „pasitikėk manimi“. Jo keliai turėjo kitą nuomonę.
Du drambliai porceliano parduotuvėje|Lempa skrenda, vanduo liejasi, aistra tvarkosi pati.
Kamasutra be sporto abonemento|22.02 pradėjo. 22.02 baigė. Ledo maišelis – abiem.
Kai partneris pasakė, kad yra lankstus|Lankstus jis buvo tik derindamas savaitgalio planus.
Gravitacijos testas|Niutonas patvirtina: veikia ir miegamajame.
Pėda tavo veide|Romantiška, jei kojinės šviežios. „Atsiprašau!“ irgi meilės kalba.
Užstrigęs mechanizmas|Sukti prieš laikrodžio rodyklę. Neveikia? Kviesti kaimyną. Ne, geriau nekviesti.
Kojos spazmas|Aistros šūksnis ar blauzdos mėšlungis? Abu skamba taip pat: „Auč!“
Naminio gyvūno žiūri|Katinas skyrė keturis balus. Penktą nuėmė už techniką.
Kutulių ataka|Nieko neišėjo, bet pilvo presas ištreniruotas. Iš juoko.
Sofa per trumpa|Meilė telpa visur. Kojos – ne visada.
Ieškant svorio centro|Paskutinį kartą matytas kažkur prie naktinės lempos.
Opa, nugarėlė!|Širdis dar dvidešimties. Nugara jau rašo skundą.
Aklasis pasimatymas su pagalve|Ji ieško jo veido. Jis ieško oro.
Vėjo malūnas|Keturios rankos, keturios kojos ir nė vieno plano.
Telefono trukdis|Skambina mama. Žinoma, kad mama.
Sraigės tempu|Net sraigė ant spintelės jau pasitikrino laikrodį.
Diskusija vidury pozos|„Beje, ar sumokėjai už internetą?“
Šaltų pėdų šokas|Minus penki laipsniai tiesiai į šonkaulius. Tai vadinama artumu.
Burito efektas|Susivyniojo dviese. Išsivynios kitą savaitę.
Klaustukas ir šauktukas|Ji galvoja „ar viskas gerai?“ Jis galvoja apie nieką. Tikrai apie nieką.
Svajonės ir realybė|Ji – filmo pabaigoje. Jis – fizioterapijos pradžioje.
Pabėgęs balansas|Balansas išėjo parnešti pieno ir negrįžo.
Taikos sutartis|Geriausia poza: sėdint, su pica. Rizikos nulis, malonumo – aštuoni gabalėliai.`.split("\n").map(x => x.split("|"));
const TALK = [
["Sutikimas","„Taip“ turi būti laisvas, aiškus ir galioja tik dabar. Tyla, nuovargis ar „na gerai“ nėra sutikimas. Bet kada gali persigalvoti, net pačiame viduryje. Niekas niekam neskolingas sekso: nei po vakarienės, nei santuokoje."],
["Kaip pasikalbėti","Kalbėkite ne lovoje ir ne ginčo metu. Pradėk nuo savęs: „Man patinka, kai…“, „Norėčiau pabandyti…“, „To nenoriu.“ Klausk ir išklausyk iki galo."],
["Patogumas","Neskubėkite. Lubrikantas nėra pralaimėjimas, o geras išradimas. Skausmas yra ženklas sustoti. Jei jis kartojasi, pasitark su ginekologu."],
["Pozos ir pastojimas","Patikimų įrodymų, kad kuri nors poza padidina tikimybę pastoti, nėra. Ir nė viena poza nuo nėštumo neapsaugo."],
["Jei jautiesi nesaugi","Jei partneris spaudžia, gąsdina ar skriaudžia, tai ne tavo kaltė. Pagalbos moterims linija: 0 800 66366, visą parą, nemokamai. Gresia pavojus: 112."]
];
const IDEAS = ["Vakaras be telefonų: jie nakvoja virtuvėje.","Parašykite vienas kitam po tris dalykus, kurie patinka.","Pasimatymas ten, kur buvote pirmą kartą.","Kartu gaminkite vakarienę ir niekam nesakykite, kad druskos per daug.","Dešimt minučių bučinių be jokio tęsinio.","Šokis svetainėje, viena daina.","Klausimų vakaras: „Kada pastaruoju metu jauteisi mylimas?“","Pirtis arba vonia dviem ir vandens stiklinė šalia.","Švelnus pasveikinimas prie durų, o ne „ar nupirkai pieno?“","Suplanuokite vakarą iš anksto. Laukimas irgi dalis malonumo."];
