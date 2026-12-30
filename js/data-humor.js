/* Humoro skyrius: originalios žinutės pagal temas */
const JCATS = { hormonai: "Hormonai", pms: "PMS", menesines: "Mėnesinės", santykiai: "Santykiai", kasdienybe: "Kasdienybė", motyvacija: "Motyvacija su šypsena" };
const JOKES_RAW = {
hormonai: `Mano hormonai šiandien susirinko be manęs. Sprendimus priima, nuotaiką keičia, o aš tik stebiu.
Hormonai pateikė ataskaitą: nuotaika stabili. Ataskaita galiojo keturias minutes.
Paklausiau hormonų, koks šiandien planas. Atsakė: „Improvizuosim.“
Estrogenai žada kalnus nuversti. Progesteronas klausia, ar tie kalnai negali palaukti po pledu.
Mano hormonai turi grupės pokalbį. Aš jame tik skaitytoja.
Hormonai kaip orų prognozė: žadėjo saulę, o man lyja dėl reklamos su šuniuku.
Ne aš persigalvojau. Pasikeitė valdyba.
Jei hormonai būtų darbuotojai, trys jau būtų gavę įspėjimą, o vienas – paaukštinimą be priežasties.
Šiandien esu rami. Hormonai turbūt pietauja.
Hormonai pasiūlė apsiverkti per receptų laidą. Balsavau prieš, bet likau mažumoje.
Mano vidinė taika turi darbo valandas. Šiandien – sanitarinė diena.
Kortizolis atėjo be kvietimo, suvalgė visas atsargas ir dar paklausė, kodėl nemiegu.
Melatoninas vėluoja. Matyt, važiuoja paskutiniu autobusu.
Oksitocinas šiandien dirba viršvalandžius: apkabinau draugę, katiną ir ką tik išdžiovintą rankšluostį.
Hormonai nekalti. Jie tik mano, kad kiekviena situacija nusipelno muzikinio takelio.
Mano kūne vyksta derybos. Kava atstovauja vyriausybei.
Ryte buvau ledkalnis, per pietus – ugnikalnis, vakare – vandens telkinys. Geografija, ne nuotaika.
Hormonai: „Verkiam?“ Aš: „Kodėl?“ Hormonai: „Aptarsim proceso metu.“
Šiandien mano skydas – makiažas, kardas – šaukštas, o priešas – savaiminio aptarnavimo kasa.
Gydytoja paklausė, ar jaučiu svyravimų. Tarp „taip“ ir „ne“ spėjau pajusti šešis.
Hormonai suplanavo generalinę repeticiją. Premjeros data nežinoma, žiūrovai jau bijo.
Nesu sudėtinga. Esu interaktyvi.
Mano emocijos šiandien važiuoja be bilieto ir kontrolės nebijo.
Hormonų orkestras groja puikiai. Tik kiekvienas – kitą kūrinį.`,
pms: `Šiandien mano energijos lygis: 2 %. Bet dramatiškumo baterija – 100 %.
Norėjau sveikai maitintis. Tada šokoladas pradėjo su manimi kalbėtis.
PMS: kai nori apkabinimo, tylos, bulvyčių ir kad niekas nekvėpuotų. Tuo pačiu metu.
Nepykstu. Tiesiog mano veidas šiandien be prierašo.
Prieš mėnesines galiu išspręsti bet kokią problemą. Pirmiausia ją sukūrusi.
Atidariau šokoladą „tik gabalėliui“. Pakuotė jau eina į plastiko konteinerį.
Verkiau, nes baigėsi makaronai. Paskui verkiau, nes radau dar vieną pakelį.
Šiandien priimu komplimentus, užkandžius ir atsiprašymus. Nebūtinai su priežastimi.
Mano kantrybė išėjo pasivaikščioti ir neatsiliepia.
PMS detektyvas: kas suvalgė ledus? Įtariamoji žiūri iš veidrodžio ir nesigaili.
Kažkas pasakė „nusiramink“. Istorikai šią akimirką vadins lūžio tašku.
Mano drabužiai šiandien susitraukė. Rytoj, spėju, vėl atsileis.
Jei tyliu, viskas gerai. Jei sakau „viskas gerai“ – skambinkit pastiprinimui.
Šiandien esu 40 % vandens, 10 % kantrybės ir 50 % traškučių.
Trys nuotaikos per vieną žinutę. Ir žinutė buvo „Ok“.
Pagalvė šiandien vienintelė mane supranta. Ir ji nesiūlo sprendimų.
Planavau būti produktyvi. Tada atsisėdau.
Dar nepradėjau erzintis. Čia tik priekabos rodomos.
Man nieko nereikia. Išskyrus tai, ką turi savo lėkštėje.
Pilvas pučiasi, pečiai skauda, bet antakiai šiandien puikūs. Švęskim, ką turim.
Mano nuotaika kaip liftas senam name: dreba, girgžda ir sustoja kur nori.
Šiandien peržiūrėjau nuotraukas nuo 2014-ųjų. Archyvas uždarytas, nosinės baigėsi.
Vidinis balsas siūlo ramybę. Vidinis skrandis siūlo picą. Skrandis kalba garsiau.
Rytojaus aš viską sutvarkys. Vargšė, ji dar nežino.`,
menesines: `Mėnesinės: vienintelis svečias, kuris ateina be skambučio ir iškart užima lovą.
Baltos kelnės pažiūrėjo į mane. Aš pažiūrėjau į kalendorių. Išsiskyrėme gražiuoju.
Šildyklė ant pilvo, arbata rankoje. Esu savo pačios sanatorija.
Įklotą rankinėje rasi visada. Išskyrus tą dieną, kai jo reikia.
Mano gimda daro remontą. Kaip ir visi meistrai – pradėjo anksčiau ir labai garsiai.
„Tik nedidelis diskomfortas“, – parašė žmogus, kuris niekada nesiglaudė prie radiatoriaus kaip prie giminaičio.
Pirma diena: horizontali padėtis patvirtinta visų komisijos narių.
Mėnesinės atėjo laiku. Pagaliau kas nors mano gyvenime laikosi grafiko.
Mėnesinės vėluoja vieną dieną, o aš jau spėjau tapti detektyve, matematike ir filosofe.
Atostogų lagaminas: trys suknelės, vienas maudymosi kostiumėlis ir mėnesinės kaip rankinis bagažas.
Ne, aš ne tinginiauju. Mano kūnas dirba vidaus apdailos darbus.
Šiandien judu grakščiai kaip gulbė. Kuri gulėtų ant šono ir valgytų sausainį.
Tyliai perduotas įklotas tualete yra stipriausia moterų diplomatijos forma.
Kompanija siūlo žygį. Aš siūlau žygį nuo sofos iki virdulio.
Menstruacinė taurelė: vienintelė taurė, kurią laimiu kas mėnesį.
Trečia diena: vėl tikiu žmonija. Atsargiai, bet tikiu.
Pilvas dejuoja, nugara pritaria, kojos balsuoja už kojines.
Mano mėgstamiausi džinsai šiandien ilsisi. Dirba tampriosios pamainos kelnės.
Mėnesinių komplektas: šildyklė, šokoladas, serialas ir ženklas „netrukdyti, vyksta procesas“.
Jei skausmui duočiau vardą, tai būtų kaimynas su grąžtu.
Programėlė pranešė: „Artėja mėnesinės.“ Ačiū, mano smakras pranešė dar vakar.
Tamponas rankinės dugne: matė tris prezidentus, bet pakuotė dar sveika. Vis tiek išmesk.
Šiandien esu karalienė. Mano sostas – sofa, karūna – susivėlęs kuodas.
Penkta diena: grįžtu į visuomenę. Prašau pasiruošti.`,
santykiai: `Paklausė, ko noriu vakarienei. Atsakiau: „Nežinau, bet ne to.“
Romantika po trisdešimties: jis pats rado garstyčias šaldytuve.
Aš nesiginčiju. Aš tik paaiškinu, kodėl teisi.
Myliu jį labiau už viską. Išskyrus akimirką, kai jis garsiai kramto.
„Tuoj ateisiu“, – pasakė jis. Užaugo kopūstai, nuskrido gandrai.
Tikra meilė: kai atiduodi paskutinį koldūną. Netikra: kai paskui tai primeni metus.
Susitarėme niekada neiti miegoti susipykę. Nemiegame jau antra para.
Jis klausia: „Kur mano kojinės?“ Lyg aš joms būčiau įsiuvusi sekiklius.
Mūsų santykiai stiprūs: kartu surinkome spintą. Liko trys varžtai, bet apie juos nekalbam.
Pasakiau, kad man nereikia dovanų. Čia buvo testas. Su žvaigždute.
Jis: „Tu tokia tyli.“ Aš: mintyse baigiu 2017 metų diskusiją. Laimiu.
Antklodę dalijamės per pusę. Mano pusė – visa.
Idealus vyras egzistuoja. Jis šiuo metu romane, 312 puslapyje.
Pirmas pasimatymas: užsisakiau salotų. Antras: užsisakiau, ko norėjau. Trečias: suvalgiau ir jo.
Meilės kalbos: dovanos, žodžiai, prisilietimai ir ištuštinta šiukšliadėžė be priminimo.
Vieniša? Ne. Turiu visą lovą ir nuotolinio valdymo pultą.
Jis žino visus futbolo rezultatus nuo 1998-ųjų, bet nežino, kur gyvena puodų dangčiai.
Draugė pasakė: „Tik neparašyk jam.“ Per tą laiką jau gavau atsakymą.
Porų joga: jis laiko rankinę, aš matuojuosi batus. Abu giliai kvėpuojam.
Geriausias komplimentas: „Pavalgei?“
Jei santykiuose reikia trečio žmogaus, tegul tai būna virėjas.
Mes papildome vienas kitą. Aš pradedu sakinį, jis klausia: „Ką?“`,
kasdienybe: `Man nereikia atostogų. Man reikia trijų dienų, kai niekas manęs neklausia, ką šiandien valgysime.
Mano kantrybė kaip telefono baterija žiemą. Atrodo, dar yra, bet niekada nežinai.
Labas rytas tiems, kurie jau atsikėlė. Užuojauta tiems, kuriuos pažadinau.
Nuėjau į kambarį. Kodėl – paaiškės kitoje serijoje.
Rankinėje turiu viską: tepalą, tris čekius, vieną auskarą. Rakto neturiu.
Spinta pilna. Apsirengti nėra kuo. Mokslas kol kas bejėgis.
Atėjau į parduotuvę pieno. Grįžau su žvakėmis, augalu ir be pieno.
Kava nėra priklausomybė. Tai mano operacinė sistema.
Skalbiniai niekada nesibaigia. Įtariu, kad jie dauginasi naktimis.
Turiu augalą, kuris dar gyvas. Pristatau jį kaip savo didžiausią karjeros pasiekimą.
Nusipirkau užrašinę, kad susitvarkyčiau gyvenimą. Dabar turiu devynias užrašines.
Kai sakau „po penkių minučių“, turiu omenyje jausmą, ne laiką.
Plaukai šiandien atrodo puikiai. Žinoma, niekur neinu.
Internetinis krepšelis: 214 eurų. Realybė: žiūriu ir uždarau. Nemokamas malonumas.
Savaitės meniu: pirmadienį ambicijos, penktadienį sumuštinis.
Plastikiniai indeliai yra. Dangteliai išvyko nenurodę naujo adreso.
Atidariau langą pasaulio naujienoms. Uždariau. Išsiviriau arbatos.
Mano žadintuvas ir aš turime toksiškus santykius. Jis nesustoja, aš vis atidėlioju.
Nagai ką tik nulakuoti. Staiga reikia rakto, piniginės, užtrauktuko ir viso gyvenimo.
Suaugusiųjų gyvenimas: džiaugtis nauja kempine indams.
Vakare galvoju, kad rytoj būsiu nauja moteris. Rytas atveža tą pačią, tik susivėlusią.
Susitvarkiau namus. Prašau ateiti per artimiausias 40 minučių.
Kojinė skalbyklėje dingo. Tikiuosi, ji laiminga su kuo nors iš kitos poros.
Šiandien laikiausi biudžeto. Nes nebuvau išėjusi iš namų.
Skambutis nuo nežinomo numerio. Pažiūrėjau, kaip jis skamba. Gražiai skambėjo.
Mano kūnas sako „sportuok“, sofa sako „būk savimi“. Sofa – geresnė draugė.
Darau dešimt darbų vienu metu. Devyni iš jų – ieškau telefono, kurį laikau rankoje.
Jei tvarka namuose atspindi vidinę būseną, tai mano viduje kažkas ką tik ieškojo pižamos.
Receptas sako „20 minučių“. Receptas nematė manęs su svogūnu.
Močiutės „truputį įdėsiu“ yra matavimo vienetas. Lygus trims lėkštėms ir maišeliui kelionei.
Tikrinu orą: +2, lietus, vėjas. Lietuviškas komplektas su nuolaida.
Gyvenimas man davė citrinų. Lietuvė manyje iškart paklausė, ar neturi ir krapų.
Vieną dieną turėsiu švarų automobilį. Kol kas turiu mobilų rudenį ant sėdynės.
Šaltibarščių sezonas – vienintelis metas, kai rožinė yra ir spalva, ir gyvenimo būdas.
Mano pokalbis su veidrodžiu: „Na, dirbam su tuo, ką turim.“ Ir turim visai neblogai.`,
motyvacija: `Tu gali viską. Bet neprivalai šiandien.
Šiandien skirk laiko sau. Net telefonas kartais prašo įkroviklio.
Tu esi nuostabi. Net jei šiandien tavo didžiausias pasiekimas buvo rasti kitą kojinę.
Mažais žingsniais irgi nueinama. Ypač iki šaldytuvo ir atgal.
Pasitikėk savimi taip, kaip katinas pasitiki, kad ta dėžė jam tinka.
Jei šiandien tik atsikėlei ir apsirengei, tai jau du punktai iš sąrašo.
Tavo vertė nesikeičia nuo to, kiek darbų perbraukei. Bet perbraukti smagu.
Niekas nežydi ištisus metus. Net kaktusas daro pertraukas.
Būk sau tokia maloni, kokia esi svetimam šuniui gatvėje.
Svajok drąsiai. Miegok ilgai. Eiliškumą rinkis pati.
Tu ne per daug. Tiesiog kai kurių žmonių indeliai per maži.
Nesėkmė yra tik pasakojimas draugėms, kuris dar nespėjo tapti juokingas.
Šiandien puiki diena pradėti. Arba tęsti. Arba pagulėti ir apie tai pagalvoti.
Net saulė kasdien leidžiasi. Ir niekas jai neprikaišioja neproduktyvumo.
Ištiesk pečius, pakelk smakrą. Ir jei gali, atleisk žandikaulį. Matai, buvai įsitempusi.
„Ne“ yra trumpas žodis su ilgomis atostogomis viduje.
Nelauk ypatingos progos. Gerasis puodelis jau metus laukia tavęs.
Tu išgyvenai visus savo blogiausius pirmadienius. Statistika tavo pusėje.
Gerk vandenį ir nesilygink. Tu irgi augalas, tik su sudėtingesnėmis emocijomis.
Jei planas A nepavyko, abėcėlėje dar 31 raidė. Lietuviška abėcėlė dosni.
Šiandien leisk sau būti „pakankamai gera“. Tai labai aukšta kategorija.
Tavo juokas yra geriausias aksesuaras. Ir nereikia ieškoti, kur padėjai.
Komplimentą priimk be „ai, čia sena suknelė“. Tiesiog: „Ačiū.“
Kartais drąsa yra išsimiegoti ir pabandyti dar kartą.
Tu esi pagrindinė veikėja. Net kai scenarijus akivaizdžiai rašytas naktį.
Pailsėk, kol dar nori, o ne kai jau privalai.
Nebūtina spindėti. Užtenka švytėti kaip šaldytuvo lemputei: kai reikia ir kam reikia.
Padėkok savo kojoms. Jos tave nešioja ir nė karto neprašė atlyginimo.`
};
const JOKES = Object.entries(JOKES_RAW).flatMap(([c, s]) => s.split("\n").map((t, i) => ({ id: c[0] + c[2] + i, c, t: t.trim() })));
