/* Juokinga Kamasutra: 100 kortelių. 1–30 su piešiniais img/k1–k30, kitos su daiktų scenomis.
   tema|sunkumas|juokas|patogumas (1–5)|situacija, nuo 31: pavadinimas|tema|...|situacija|komentaras|daiktai */
const KC = { kla: "Klasikinės, bet komiškos", akr: "Akrobatika be pasiruošimo", teo: "Teorija prieš realybę", pra: "Pradedantiesiems", pav: "Kai abu pavargę", lan: "Lankstus ir lenta", nes: "Juokingos nesėkmės", rom: "Romantiškos katastrofos", bal: "Baldų išbandymai", pus: "Pusiausvyros iššūkiai" };
const K_A = `pus|4|5|1|Abu stovi ant vienos kojos ant lovos. Lova turi savo planų.
lan|4|5|2|Kojos susipynė taip, kad savo pėdos nebeatpažįsta nė vienas.
lan|5|5|1|Ji tiltelyje, jis po tilteliu. Eismas sustabdytas.
pav|1|4|4|Vienas dar ieško trečio puslapio, kitas jau knarkia.
akr|5|5|1|Abu ant galvų prie lovos krašto. Vaizdas gražus, kvėpuoti sunku.
bal|3|5|1|Fotelis vienam, lankytojai du, vietos – pusei.
akr|5|5|1|Iškėlimas kaip filme, tik be repeticijų ir be kaskadininko.
nes|3|5|2|Vienas judesys, ir keliauja lempa, vanduo bei orumas.
pav|3|4|1|Po dviejų minučių abu ieško tepalo sąnariams.
lan|2|4|3|Pasirodo, „lankstus“ buvo apie darbo grafiką.
nes|3|5|1|Romantika prasidėjo ant lovos, baigėsi ant kilimo.
rom|2|5|2|Švelnus judesys, netikslus nusileidimas, pėda skruoste.
lan|4|5|1|Įėjimas buvo lengvas. Išėjimo planas nepridėtas.
nes|2|4|1|Pačiu gražiausiu momentu blauzda pareiškia savo nuomonę.
rom|1|5|3|Viskas būtų gerai, jei ne Ryžės žvilgsnis. Ir ne Diukos klausimai akyse.
rom|1|5|5|Vienas netyčia pakuteno, ir rimtis baigėsi visam vakarui.
bal|2|4|2|Sofa sakė „trivietė“. Meluoja kaip visada.
pus|4|5|1|Stovint ant čiužinio svorio centras tampa filosofine sąvoka.
nes|3|5|1|Pasisuko staigiai. Nugara atsakė garsiau.
teo|2|4|2|Teorijoje pagalvė skirta patogumui. Praktikoje ji laimėjo.
pus|5|5|1|Sukimasis prasidėjo gražiai, sustoti niekas nemokėjo.
rom|1|4|3|Telefonas vibruoja ant spintelės ir laukia dėmesio.
pav|2|4|3|Judama taip lėtai, kad laikrodis pradeda nuobodžiauti.
kla|1|5|4|Aplinka romantiška, tema – komunaliniai mokesčiai.
rom|1|5|2|Šiltas vakaras, ledinės pėdos, vienas riksmas.
pra|1|5|4|Norėjosi jaukumo po antklode. Gavosi šventinis suktinukas.
teo|1|4|5|Vienoje lovoje, bet skirtinguose filmuose.
teo|3|5|2|Vienas jaučiasi filme, kitas – reabilitacijos centre.
pus|4|5|1|Vienas sluoksnis pagalvių per mažai, viena koja per daug.
pra|1|5|5|Po visų bandymų nugali tai, kas veikia visada: pica.`.split("\n").map(l => l.split("|"));
const K_B = `Romantika prieš gravitaciją|akr|5|5|1|Kojos ant sienos, galva žemyn, drąsa aukštyn.|Gravitacija laimi 1:0. Kaip ir vakar.|🧲🙃💘
Kairė koja ieško dešinės|lan|3|4|2|Po antklode keturios kojos ir nė viena neatsiliepia.|Radai? Pakratyk. Ne, čia mano.|🧦🔦🦶
Kai sofa pasiduoda pirmoji|bal|3|5|2|Kažkas trakštelėjo. Tikimės, kad baldas.|Garantija tokio naudojimo nenumato.|🛋️💥🔩
Krevetė ir samanė|kla|1|4|4|Vienas susirietęs, kitas paplitęs per visą lovą.|Biologai šios simbiozės dar neaprašė.|🦐🍄🛏️
Sustingęs tango|pus|4|4|2|Paskutinis žingsnis pavyko. Atsitiesti – ne.|Ar yra salėje kineziterapeutas?|💃🕺🧊
Antklodės diplomatija|pav|1|4|4|Du žmonės, viena antklodė, jokių susitarimų.|Derybos nutrūko 2.14 val. nakties.|🛌⚖️🥶
Kėdė su charakteriu|bal|3|5|1|Ant kėdės su ratukais romantika turi savo kryptį.|Kita stotelė – knygų lentyna.|🪑🛞📚
Lenta ir guma|lan|4|5|2|Ji sulinko perpus. Jis sulinko tik antakį.|Komanda subalansuota: vidurkis geras.|🪵🎀🤸
Pagalvių tvirtovė|pra|2|4|4|Pastatėte patogumą iš devynių pagalvių. Įėjimo pamiršote.|Architektai ploja, įsimylėjėliai laukia leidimo.|🏰🛏️🧱
Šaukštelis be stalčiaus|kla|1|3|5|Apsikabinote šonu, tik ranka po kaimynu jau nejaučia nieko.|Ranka išėjo atostogų. Grįš su dilgčiojimu.|🥄🥄💤
Uždususi romantika|pav|2|4|2|Trečias aukštas be lifto, o planuota buvo daug.|Atsiprašau, čia ne aistra. Čia laiptai.|🫁🏃💗
Durų staktos drama|bal|4|5|1|Filme tai atrodė lengva. Filme stakta nebuvo 1974 metų.|Dažas nusilupo, orumas taip pat.|🚪🎬🩹
Undinė seklumoje|rom|3|4|2|Vonia buvo skirta vienam. Vanduo jau koridoriuje.|Kaimynai apačioje irgi pajuto bangą.|🧜‍♀️🛁🌊
Dvigubas „oi“|nes|2|5|2|Abu pasilenkė bučiniui tuo pačiu metu. Kaktomis.|Žvaigždės buvo. Tik ne tokios.|💫🤕💋
Ledų pardavėjas|rom|2|4|3|Skani idėja su ledais. Pamiršta, kad jie šalti.|Desertas pavyko, aplodismentai virto drebuliu.|🍦🥶😱
Džiunglių šauksmas|kla|2|5|3|Norėjosi aistringo garso. Išėjo žąsis.|Kaimynų šuo atsiliepė su pagarba.|🦍📣🪿
Origami naujokams|lan|4|5|1|Pagal instrukciją turėjo gautis gervė. Gavosi servetėlė.|Lankstyti per punktyrą. Punktyro nerasta.|📄🦢😵
Vėlyvas traukinys|pav|1|3|4|Pusiaukelėje abu nutarė truputį užmerkti akis.|Kita stotis – rytas.|🚂😴🌙
Čiužinio banglentė|pus|4|5|1|Spyruoklės siūbuoja, jūs siūbuojate, bet ne kartu.|Banga atėjo ir išsinešė pagalvę.|🏄🛏️🌊
Mamos portretas|rom|1|5|3|Viskas puiku, kol pastebi žvilgsnį nuo sienos.|Mama, čia ne tai, ką galvoji. Čia blogiau.|🖼️👵😳
Rakinama spyna|lan|3|4|2|Pirštai susipynė, plaukai įsipainiojo į sagą.|Reikia žirklių arba kantrybės. Kantrybės nėra.|🔐💇‍♀️✂️
Skubus užsakymas|pra|1|4|4|Turite dvylika minučių, kol iškeps lazanija.|Laikmatis pyptelėjo tiksliai per įžangą.|⏲️🍝😅
Kilimo nudegimas|nes|3|4|1|Ant grindų atrodė laukiniška. Keliai mano kitaip.|Kilimas prisimins. Keliai – dar ilgiau.|🔥🦵🩹
Romeo ant palangės|rom|4|5|1|Romantiškas pasirodymas per langą. Pirmas aukštas, bet erškėtis.|Džuljeta atnešė pincetą.|🌹🪟🩹
Sinchroninis plaukimas|akr|3|5|2|Ritmas turėjo būti bendras. Vienas šoka valsą, kitas techno.|Teisėjai skiria 2,5 už šypseną.|🏊🎵🤹
Stalas ne pietums|bal|4|5|1|Nustumti viską ranka atrodo įspūdingai. Tada tenka valyti.|Sriubos buvo gaila labiausiai.|🍽️🥣💥
Kaktusas ir balionas|lan|2|4|3|Vienas tris dienas nesiskutęs, kitas labai jautrus kuteniui.|Kiekvienas bučinys – su garso efektais.|🌵🎈😆
Tyliai, vaikai miega|pav|2|5|3|Kiekvienas girgždesys skamba kaip fejerverkas.|„Mama, ką jūs darot?“ – „Tvarkom lovą!“|🤫🧸🚸
Šuns nuomonė|rom|1|5|3|Diuka mano, kad žaidžiate. Ir irgi nori.|Atneštas kamuoliukas padėtas tiesiai ant krūtinės.|🐶🎾❤️
Katės teismas|rom|1|5|3|Ryžė žiūri nuo spintos. Ji nemirksi.|Nuosprendis: kalti. Bausmė: vakarienė jai.|🐱⚖️🍗
Statybininkų pertrauka|teo|2|4|3|Pagal schemą trūksta vienos rankos ir dviejų varžtų.|Kaip visada, lieka viena nereikalinga detalė.|👷🔧🧩
Saldus gyvenimas|nes|2|5|2|Medus turėjo būti romantiškas. Dabar esate suklijuoti.|Patalynė prašo politinio prieglobsčio.|🍯🐝🛏️
Aukštyn kojomis|akr|5|5|1|Žvakė prie sienos trisdešimt sekundžių. Planuota.|Realybė: keturios sekundės ir paveikslas.|🕯️🤸🖼️
Laiko mašina|pra|1|4|4|Pakartoti pirmą kartą po dešimties metų. Tada nugarai irgi buvo dešimčia metų mažiau.|Siela pasiruošusi, stuburas prašo dokumentų.|⏳💞🦴
Lauko virtuvė|rom|3|5|1|Romantika pievoje. Skruzdėlės kviečiamos nebuvo.|Atėjo visos. Su giminėmis.|🏕️🐜🌾
Palapinės kinas|pus|3|5|1|Šviesa palapinėje viduje. Šešėliai lauke.|Kempingas plojo atsistojęs.|⛺🔦👏
Persirengėlių vakaras|nes|2|5|3|Kostiumas užstrigo ties galva. Ilgam.|Superherojau, mirktelk, jei reikia pagalbos.|🦸🤐✂️
Šalto dušo tiesa|rom|3|5|1|Dušas dviem: vienas po karštu vandeniu, kitas po sienos šalčiu.|Keitimasis vietomis: šlapia versija šachmatų.|🚿🥶♟️
Horoskopo poza|teo|2|3|3|Žvaigždės žadėjo aistrą. Žvaigždės nežinojo apie lumbagą.|Merkurijus kaltas. Vėl.|♌🔮🌠
Automobilio jauniklis|bal|5|5|1|Galinė sėdynė, pavarų svirtis ir vairas su signalu.|Pypt! Sveiki, kaimynai.|🚗📯😬
Tyrinėtojų ekspedicija|pra|1|4|4|Tamsu, ieškote vienas kito, randate šviesos jungiklį.|Kolumbas irgi ieškojo Indijos.|🧭🌑💡
Tinginių olimpiada|pav|1|4|5|Abu guli ir laukia, kol pradės kitas.|Auksas abiem. Atsistoti atsiimti niekas nesiruošia.|🥇🛌🦥
Žirgas be raitelio|kla|3|5|2|Prašiau „lėtai“. Gavau hipodromą.|Raitelė iškrito antrame posūkyje. Sveika.|🐎🏇😵
Puodo dangtis|kla|1|4|4|Sako, kiekvienam puodui yra dangtis. Šis ne nuo to rinkinio.|Vis tiek uždengia. Truputį kreivai.|🍲🥘💕
Kosminė stotis|akr|4|4|2|Nesvarumo pojūtis truko pusę sekundės.|Hiustonai, turime grindis.|🚀🛸🧑‍🚀
Vertėjo reikia|teo|1|4|4|„Kairiau.“ – „Tavo ar mano kairiau?“ – „Kitos kairės!“|Navigacija perskaičiuoja maršrutą.|🗺️↔️🤷
Susiraukęs ežiukas|lan|2|4|3|Vienas susirietė į kamuolį, kitas nežino, nuo kurios pusės prieiti.|Švelniai. Ir su obuoliu.|🦔🍎💗
Pirmoji pamoka|pra|1|3|4|Abu labai mandagūs. „Prašom.“ – „Ne, prašom jūs.“|Etiketo knyga verkia iš laimės.|📖🎩🙇
Mazgas skautui|lan|4|5|1|Žinote penkis mazgus. Šis – šeštas.|Atrišti gali tik tas, kas užrišo. O kas užrišo?|🪢🏕️🤔
Vandens lova|bal|4|5|2|Kiekvienas judesys grįžta su palūkanomis.|Jūrligė taip pat yra kelionė dviese.|💦🛏️🤢
Bokštas be pamatų|pus|5|5|1|Vienas ant kito kaip kaladėlės.|Žaidimas baigtas. Kas ištraukė apatinę?|🗼🧱🙈
Kava per anksti|pav|1|4|4|Šeštą ryto geri ketinimai, šeštą penkios – vėl miegas.|Žadintuvas laimėjo pagal taškus.|☕⏰😪
Apelsino žievelė|nes|2|5|2|Perskaityta žurnale: „paslaptingas citrusinis ritualas“.|Sultys akyje. Paslaptis atskleista.|🍊👁️😭
Karnavalo finalas|rom|2|4|3|Rožių žiedlapiai ant lovos. Ir, pasirodo, amaras.|Romantika gyva. Tikrąja to žodžio prasme.|🌹🐛🎭
Užmirštas dubuo|bal|2|5|2|Šokote ant lovos, o ten buvo spragėsiai.|Traški aistra, sūrus finalas.|🍿🛏️🫣
Sulipę magnetai|kla|1|3|5|Paprasčiausias apkabinimas, kurio niekas nenori baigti.|Sudėtingumas nulis, poveikis – savaitė.|🧲💞🫂
Batutas suaugusiems|akr|4|5|1|Skaičiuojate iki trijų. Vienas pašoka ties dviem.|Matematika ir meilė: sudėtinga.|🤸‍♀️3️⃣💥
Vakaro žinios|pav|1|4|4|Fone kalba apie orus, jūs tylite apie jausmus.|Naktį debesuota, vietomis švelnu.|📺🌦️🛋️
Egiptietiškas profilis|lan|3|4|2|Rankos kaip ant freskos, kaklas taip pat nebesisuka.|Istorikai rado, chiropraktikas patvirtino.|🏺🐪🧑‍⚕️
Kosulio finalas|nes|1|4|3|Pačiu švelniausiu momentu užspringai savo seile.|Aistra nutrūko, bet Heimlichas būtų didžiavęsis.|😮‍💨🫢💧
Vienaragio raganosis|teo|3|5|2|Įsivaizdavai eleganciją su karčiais. Veidrodis rodo kitką.|Veidrodį pasukti į sieną.|🦄🦏🪞
Vieta prie sienos|pra|1|4|3|Klausimas, kas miega prie sienos, sprendžiamas jau valandą.|Siena pasirinko tylą.|🧱🛏️⚔️
Elektros iškrova|nes|1|5|3|Vilnonės kojinės, kilimas ir pirmas prisilietimas.|Tarp mūsų tikrai yra kibirkštis. Auč.|⚡🧦😵
Dviračių žygis|kla|3|4|2|Pedalai suktųsi, jei būtų dviratis.|Šalmas rekomenduojamas.|🚲⛑️😅
Mėnulio trauka|rom|2|4|3|Atidarėte langą dėl romantikos. Įskrido uodas.|Trečias dalyvis patvirtintas. Jis vienintelis pavalgė.|🌕🦟🩸
Keturių rankų pianinas|teo|2|4|3|Groti turėjote kartu. Vienas groja maršą.|Publika prašo biso. Ne to.|🎹🖐️🎼
Lagaminas be ratukų|bal|3|5|1|Viešbučio lova tokia siaura, kad verčiatės tik susitarę.|Vienas, du, trys – ir abu ant grindų.|🧳🏨🛏️
Kalėdų dovana|pra|1|5|4|Kaspinas atrodė gera idėja, kol neprireikė jo atrišti.|Prašom neplėšti popieriaus, dar pravers.|🎁🎀🎄
Vieno piršto stovėsena|pus|5|5|1|Trauki antklodę koja, laikaisi vienu pirštu, šypsaisi dantimis.|Cirkas skambino. Siūlo stažuotę.|☝️🎪🤡
Taika po žygio|pav|1|4|5|Po visų bandymų gulite greta ir juokiatės.|Šitą pozą mokate geriausiai. Diplomas jau pakeliui.|🕊️😂🏅`.split("\n").map(l => l.split("|"));
const KAMA = [...KAMA30.map((x, i) => { const a = K_A[i]; return { t: x[0], k: x[1], c: a[0], d: +a[1], h: +a[2], p: +a[3], s: a[4], i }; }), ...K_B.map((a, i) => ({ t: a[0], c: a[1], d: +a[2], h: +a[3], p: +a[4], s: a[5], k: a[6], e: [...new Intl.Segmenter("lt", { granularity: "grapheme" }).segment(a[7])].map(x => x.segment), i: i + 30 }))];
const KDARE = ["Per dešimt sekundžių nuspręskite: išdrįstumėte ar ne? Atsakykite kartu, garsiai.", "Suvaidinkite šią sceną apsirengę. Pralaimi tas, kas pirmas nusijuokia.", "Kiekvienas įvertinkite sceną balais. Jei nesutampa, verdate arbatą kartu.", "Sugalvokite šiai scenai naują pavadinimą. Geriausias laimi masažą pečiams.", "Papasakokite, kada jums nutiko kažkas panašiai juokingo.", "Vienas pasakoja sceną kaip sporto komentatorius, kitas daro garsus."];
