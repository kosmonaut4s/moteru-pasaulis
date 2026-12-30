/* Santykių testai. ty: tipų testas (atsakymai atitinka rezultatus eilės tvarka), sc: skalė 1–4 ir trys lygiai, duo: žaidimas dviem.
   Rezultatas: pavadinimas | paaiškinimas | stipriosios pusės | galimi sunkumai | patarimai ; ; | klausimai ; ; */
const T_RAW = [
{ id: "kalba", ic: "i-sirdele", t: "Kokia tavo meilės kalba?", ty: ["zodziai", "laikas", "dovanos", "darbai", "artumas"], q: `Po sunkios dienos labiausiai norisi|išgirsti „tu šaunuolė, viskas bus gerai“|kad kas nors ramiai pasėdėtų šalia|rasti mažą skanėstą ant stalo|kad vakarienė jau būtų paruošta|ilgo apkabinimo
Gimtadienį padaro ypatingą|nuoširdus atvirukas ar kalba|visa diena kartu|apgalvota dovana|kai viskuo pasirūpina kiti|bučiniai ir glėbiai nuo ryto
Labiausiai skaudina|šiurkštūs žodžiai|kai žmogus vis žiūri į telefoną|pamiršta sukaktis|neištesėti pažadai padėti|šaltumas ir atstumas
Meilę pati rodai dažniausiai|komplimentais ir žinutėmis|atidėdama viską ir būdama kartu|parnešdama ką nors mažo|sutvarkydama reikalus|prisiglausdama
Geriausias penktadienis|ilgas pokalbis su gražiais žodžiais|pasivaikščiojimas dviese|staigmena maišelyje|kažkas sutvarkė namus už mane|serialas susivijus po pledu
Labiausiai jautiesi mylima, kai|tave pagiria prie kitų|tavęs klausosi iki galo|prisimena, ką minėjai prabėgomis|pastebi, kad pavargai, ir padeda|paima už rankos gatvėje`, r: `Palaikymo žodžiai|Tau svarbu, kad meilė būtų ištarta. Geras sakinys gali nešti tave visą savaitę.|Moki padrąsinti ir pastebėti gera.|Kritika tave gali sužeisti giliau, nei kitas tikisi.|Paprašyk konkrečiai: „Man gera, kai pasakai…“;Rašyk partneriui tai, ką pati norėtum išgirsti;Ginčo metu sutarkite nevartoti pravardžių|Kokie žodžiai tave palaiko labiausiai?;Kurį mano sakinį prisimeni iki šiol?
Kokybiškas laikas|Tau svarbiausia yra dėmesys. Dvidešimt tikrų minučių verčiau už visą vakarą šalia ekrano.|Moki būti čia ir dabar, gilini ryšį.|Užimtas partneris gali atrodyti abejingas, nors toks nėra.|Įtraukite bendrą laiką į kalendorių;Padėkite telefonus kitame kambaryje;Pasakyk, kada tau svarbiausia būti kartu|Kada paskutinį kartą jauteisi tikrai kartu?;Ką galėtume daryti kas savaitę?
Dovanos|Ne kaina, o mintis. Mažas daiktas tau sako: „Galvojau apie tave.“|Pastebi smulkmenas ir moki nustebinti.|Kitas gali klaidingai palaikyti tai materializmu.|Paaiškink, kad svarbus gestas, ne suma;Turėk bendrą norų sąrašą;Džiaukis ir netobulomis dovanomis|Kokia dovana tau reiškė daugiausia?;Koks mažas ženklas tave nudžiugintų rytoj?
Pagalba ir darbai|Tau meilė yra veiksmažodis. Išnešta šiukšlė kartais romantiškesnė už eilėraštį.|Esi patikima, tavimi galima pasikliauti.|Gali daryti per daug ir tyliai kaupti nuoskaudas.|Prašyk pagalbos garsiai, neverta tikėtis, kad atspės;Pasidalykite darbus aiškiai;Pastebėk ir pagirk kito indėlį|Koks darbas tave labiausiai slegia?;Ką galėčiau perimti visam laikui?
Fizinis artumas|Prisilietimas tau yra ramybės mygtukas. Tai apkabinimas, ranka ant peties, ne tik seksas.|Moki nuraminti be žodžių.|Kai kitas nori erdvės, gali pasijusti atstumta.|Susitarkite dėl pasisveikinimo ir atsisveikinimo apkabinimų;Atskirkite švelnumą nuo sekso;Klausk, koks prisilietimas dabar tinka|Koks prisilietimas tave nuramina?;Kada tau reikia erdvės?` },
{ id: "romantika", ic: "z4", t: "Koks tavo romantikos tipas?", ty: ["kine", "jauki", "nuotykiu", "praktiska"], q: `Tobulas pasimatymas|žvakės, suknelė ir muzika|pledas, arbata ir jokio plano|naktinis žygis ar nežinomas miestas|geras maistas, trumpa eilė ir laiku namo
Gėlės|taip, ir didelė puokštė|viena lauko gėlė iš pasivaikščiojimo|geriau sėklos, pasodinsim kur nors slaptai|geriau vazoninė, ilgiau laikys
Bučinys turėtų būti|lietuje, su styginiais fone|virtuvėje, laukiant virdulio|ant kalno viršūnės|prieš darbą, kasdien, be išimčių
Meilės laiškas|privalo turėti poezijos|užtenka lipduko ant puodelio|geriau žemėlapis su kryžiuku|pirkinių sąrašas su širdele
Sukaktį švenčiame|puošniai|namie, po senovei|kelionėje|naudingai: pagaliau perkam čiužinį`, r: `Kino romantikė|Tau patinka ženklai, gestai ir muzikinis takelis. Meilė turi teisę į mažą teatrą.|Moki sukurti šventę iš nieko.|Kasdienybė gali atrodyti per blanki.|Planuokite vieną iškilmingą vakarą per mėnesį;Pastebėk ir tylius gestus;Papasakok partneriui, kokio scenarijaus nori|Kokia scena iš filmo tinka mums?;Ką kasdienybėje galėtume pagražinti?
Jaukumo karalienė|Tavo romantika kvepia arbata ir švaria patalyne. Tikrumas svarbiau už efektus.|Kuri namus, į kuriuos norisi grįžti.|Kartais jaukumas virsta rutina.|Kartą per mėnesį išeikite iš namų;Įveskite savo mažą ritualą;Kvieskite partnerį jaukumą kurti kartu|Koks mūsų ritualas tau brangiausias?;Ko seniai nedarėme?
Nuotykių ieškotoja|Tau meilė yra „važiuojam!“. Bendri įspūdžiai jus suartina.|Esi smalsi ir drąsi.|Ramybė gali atrodyti kaip nuobodulys.|Sudarykite nuotykių sąrašą nuo mažų iki didelių;Palikite vietos poilsiui;Paklausk, ko bijo partneris|Koks nuotykis tave viliotų šį sezoną?;Kada tau užtenka ramybės?
Praktiška širdis|Meilė yra pripūstos padangos ir užsukta dušo galva. Juokinga? Ne, patikima.|Tavimi galima remtis.|Kitam gali trūkti žodžių ar žaismės.|Pridėk prie darbo vieną gražų sakinį;Kartais rinkis nenaudingą, bet smagų variantą;Priimk romantiką be „kiek kainavo?“|Koks mano darbas tau yra meilės ženklas?;Kada paskutinį kartą kvailiojome?` },
{ id: "pazisti", ic: "i-klaus", t: "Ar gerai pažįsti partnerį?", duo: 1, q: `Kas pirmiau: kava ar tyla?|Kava|Tyla|Pusryčiai|Telefonas
Tobulas vakaras?|Namie|Su draugais|Restorane|Gamtoje
Ko bijo labiausiai?|Vorų ir gyvačių|Aukščio|Viešai kalbėti|Prarasti artimą žmogų
Laimėjus tūkstantį eurų, pirmiausia|sutaupytų|išleistų kelionei|pirktų daiktą sau|padovanotų ar pasidalytų
Kaip elgiasi supykęs žmogus?|Tyli|Kalba garsiai|Tvarkosi ar dirba|Išeina prasivaikščioti
Mėgstamiausias metų laikas?|Pavasaris|Vasara|Ruduo|Žiema
Kas labiausiai erzina?|Netvarka|Vėlavimas|Triukšmas|Melas
Geriausia dovana?|Daiktas|Įspūdis|Laikas kartu|Kažkas pagaminta ranka
Ką renkasi: saldu ar sūru?|Šokoladas|Traškučiai|Vaisiai|Viską iš eilės
Ko dabar labiausiai reikia?|Poilsio|Palaikymo|Nuotykio|Aiškumo` },
{ id: "pasitikejimas", ic: "i-spyna", t: "Kiek pasitikėjimo yra jūsų santykiuose?", sc: 1, q: `Galiu pasakyti partneriui nemalonią tiesą.
Tikiu, kad partneris laikosi susitarimų.
Jaučiuosi rami, kai būname atskirai.
Mano paslaptys su partneriu yra saugios.
Kai suklystu, nebijau prisipažinti.
Galiu paprašyti pagalbos.
Mes neturime tikrinti vienas kito telefonų.`, r: `Pasitikėjimas dar auga|Šiuo metu daug kas kelia abejonių. Priežasčių gali būti įvairių: praeities patirtis, melas, neaiškumas.|Pastebi, kas negerai, o tai pirmas žingsnis.|Tikrinimas ir spėliojimas vargina abu.|Susitarkite dėl vieno mažo pažado per savaitę ir jo laikykitės;Kalbėkite apie jausmą, ne apie kaltę;Jei bijai partnerio reakcijos, pasikalbėk su kuo nors iš šalies|Kas tau padėtų jaustis saugiau?;Kada pasitikėjimas pašlijo?
Tvirtas pagrindas su plyšeliais|Daugeliu dalykų pasitikite, bet yra temų, kurių vengiate.|Turite patirties, kai galėjote vienas kitu remtis.|Nutylėjimai gali kauptis.|Kartą per savaitę pasikalbėkite be telefonų;Įvardykite vieną vengiamą temą;Pastebėkite ištesėtus pažadus|Apie ką mums sunkiausia kalbėti?;Kada tau su manimi saugiausia?
Remiatės vienas į kitą|Jauti saugumą ir laisvę vienu metu.|Atvirumas, savarankiškumas, ramybė.|Galima pradėti laikyti tai savaime suprantamu dalyku.|Padėkokite už patikimumą;Išlaikykite asmeninę erdvę;Ir toliau kalbėkitės anksti, o ne vėlai|Už ką mes galime sau padėkoti?;Kaip tai išsaugosime?` },
{ id: "konfliktai", ic: "i-dalytis", t: "Kaip sprendžiate konfliktus?", ty: ["ugnis", "tyla", "taika", "sprendimas"], q: `Kyla ginčas. Pirmas tavo judesys|pasakyti viską iškart|nutilti arba išeiti|pajuokauti, kad tik nesipyktume|išsiaiškinti, kas tiksliai nutiko
Po ginčo|greitai atlėgsta|dar dieną tyliu|atsiprašau, net jei ne aš kalta|sutariame, ką darysime kitaip
Labiausiai bijai|likti neišgirsta|pasakyti per daug|prarasti ryšį|kad problema kartosis
Balsas ginče|pakyla|dingsta|suminkštėja|lieka ramus
Kai partneris pyksta|atsakau tuo pačiu|užsidarau|raminu|klausiu, ko reikia`, r: `Ugnikalnis|Jausmai išeina greitai ir garsiai. Už tai retai lieka paslapčių.|Atvirumas, greitas atlėgimas.|Žodžiai gali sužeisti anksčiau, nei spėji pagalvoti.|Įveskite pertraukos ženklą;Pirma vienas sakinys apie jausmą, tada faktai;Grįžkite prie pokalbio sutartu laiku|Kokio tono tau niekada nereikėtų?;Kaip suprasti, kad reikia pertraukos?
Tylos meistrė|Tau reikia laiko susidėlioti mintis.|Nesakai to, ko gailėtumeisi.|Kitas tylą gali suprasti kaip bausmę.|Pasakyk: „Man reikia valandos, grįšiu“;Užsirašyk mintis;Susitark dėl konkretaus laiko tęsti|Ką tau reiškia mano tyla?;Kiek laiko pertraukos užtenka?
Taikdarė|Ryšys tau svarbiau už pergalę.|Švelnumas, gebėjimas nuraminti.|Savo poreikius gali nustumti į šalį.|Prieš atsiprašydama pasitikrink, ar tikrai dėl to kalta;Pasakyk bent vieną savo norą;Taika be sprendimo ilgai netrunka|Kada nusileidi, nors nenori?;Ko tau iš tikrųjų reikia?
Sprendėja|Ieškai priežasties ir plano.|Aiškumas, atsakomybė.|Kitas gali norėti būti išklausytas, o ne pataisytas.|Paklausk: „Tau reikia patarimo ar apkabinimo?“;Pripažink jausmą prieš siūlydama planą;Nelaikyk pokalbio darbo susirinkimu|Kada tau užtenka, kad tik išklausyčiau?;Kas mums pavyko praėjusį kartą?` },
{ id: "atvirumas", ic: "i-knyga", t: "Ar jūsų bendravimas atviras?", sc: 1, q: `Kalbame ne tik apie buitį, bet ir apie jausmus.
Galiu pasakyti „man tai nepatinka“ be baimės.
Partneris manęs klausosi nepertraukdamas.
Apie pinigus kalbame aiškiai.
Apie artumą ir norus kalbame be gėdos.
Klausiame, užuot spėlioję.
Po nemalonaus pokalbio vis tiek jaučiamės artimi.`, r: `Pokalbiai dar slepiasi|Daug kas lieka viduje. Gal trūksta laiko, gal saugumo, gal žodžių.|Nori suprasti, kas vyksta.|Spėliojimai užpildo tuščias vietas.|Pradėkite nuo penkių minučių per dieną;Naudok „aš jaučiu“, o ne „tu visada“;Išbandykite klausimų žaidimą|Kas tau trukdo pasakyti?;Kokia tema būtų lengviausia pradžia?
Kalbatės, bet ne apie viską|Daug kas veikia, tačiau kai kurios durys pravertos tik truputį.|Geras kasdienis ryšys.|Jautrios temos atidedamos.|Išsirinkite vieną temą šiam mėnesiui;Kalbėkitės einant: greta lengviau nei akis į akį;Pabaigoje apibendrinkite, ką išgirdote|Ką išgirdai mano žodžiuose?;Ko dar nepaklausėme?
Atviros durys|Galite kalbėti ir apie smagius, ir apie sunkius dalykus.|Smalsumas, pagarba, aiškumas.|Kartais norisi aptarti viską iki smulkmenų.|Palikite vietos tylai;Saugokite šią įprastą erdvę įtemptu metu;Dalykitės ir svajonėmis|Koks pokalbis mus pakeitė?;Apie ką norėtum pasvajoti?` },
{ id: "pavydas", ic: "i-lasas", t: "Koks tavo pavydo lygis?", sc: 1, inv: 1, q: `Nerimauju, kai partneris bendrauja su kitais patraukliais žmonėmis.
Noriu žinoti, kam jis rašo.
Lyginu save su partnerio buvusiomis.
Pykstu, kai partneris laiką leidžia be manęs.
Tikrinu socialinius tinklus ar telefoną.
Įsivaizduoju blogiausią scenarijų be įrodymų.
Mano pavydas sukelia ginčų.`, r: `Rami jūra|Pavydas užsuka retai ir ilgai neužsibūna.|Pasitiki savimi ir partneriu.|Partneris kartais gali norėti daugiau dėmesio ženklų.|Vis tiek pasakyk, kai kas nors nemalonu;Rodyk dėmesį ir be progos;Aptarkite savo ribas|Kokios ribos mums abiem tinka?;Kada jautiesi svarbiausia(s)?
Bangos kartais pakyla|Pavydas ateina, bet dažniausiai su juo susitvarkai.|Moki pastebėti savo jausmus.|Nuovargis ir nesaugumas gali jį sustiprinti.|Įvardyk jausmą, o ne kaltinimą;Paklausk savęs, kas yra faktas, o kas spėjimas;Paprašyk to, kas ramina|Kas tau padeda nurimti?;Kokia situacija sunkiausia?
Audros įspėjimas|Pavydas atima daug ramybės. Tai jausmas, ne nuosprendis, ir su juo galima dirbti.|Tau labai rūpi ryšys.|Tikrinimas ir draudimai gali virsti kontrole.|Atidėk tikrinimą dešimčiai minučių ir pakvėpuok;Pasikalbėk su psichologu, jei nerimas nuolatinis;Jei kontroliuoja, seka ar gąsdina tave, tai nėra meilė: 0 800 66366|Ko iš tikrųjų bijau?;Kokios pagalbos man reikia?` },
{ id: "demesys", ic: "dovana", t: "Ar mokate vienas kitam parodyti dėmesį?", sc: 1, q: `Pasisveikiname ir atsisveikiname šiltai.
Pastebime, kai kitas pavargęs.
Dėkojame už kasdienius darbus.
Prisimename svarbias datas ir smulkmenas.
Randame laiko tik mums dviem.
Vienas kitą pagiriame.
Klausiame, kaip praėjo diena, ir išklausome.`, r: `Dėmesys pasimetė skalbiniuose|Gyvenimas šiuo metu garsesnis už švelnumą. Taip nutinka daugeliui.|Tai galima pakeisti mažais žingsniais.|Kaupiasi jausmas „manęs nemato“.|Vienas „ačiū“ per dieną;Šešių sekundžių bučinys prie durų;Vienas vakaras be ekranų|Koks mažas ženklas tau reikštų daug?;Kada jautiesi nematoma(s)?
Šilta, bet nenuosekliai|Dėmesio yra, tik jis ateina bangomis.|Moka vienas kitą nudžiuginti.|Įtemptu metu jis dingsta pirmas.|Susikurkite vieną nekintamą ritualą;Užsirašykite viena kito norus;Švęskite mažas pergales|Kuris mūsų ritualas veikia?;Ko trūksta užimtomis savaitėmis?
Švelnumo ekspertai|Pastebite vienas kitą kasdien.|Dėkingumas, šiluma, smulkmenos.|Gali pritrūkti staigmenų.|Kartais nustebinkite;Nepamirškite dėmesio sau;Pasakykite, ką kitas daro gerai|Kas tave nudžiugino šią savaitę?;Kokios staigmenos norėtum?` },
{ id: "charakteris", ic: "vip", t: "Koks jūsų santykių charakteris?", ty: ["komanda", "fejerverkas", "uostas", "komedija"], q: `Jūsų šeštadienis|su sąrašu ir varnelėmis|kas žino, gal jau važiuojam|lėtas, tylus, su pyragu|juokiamės iš to, kas sudegė
Draugai apie jus sako|jie viską suspėja|su jais nenuobodu|pas juos gera užsukti|jie patys sau serialas
Sunkią dieną|pasidalijame darbus|išsikraunam ir susitaikom|apsikabinam ir tylim|randam, iš ko pasijuokti
Jūsų supergalia|planavimas|aistra|ramybė|humoras
Didžiausia rizika|pamiršti pailsėti|perdegti|užmigti rutinoje|nujuokauti rimtą temą`, r: `Svajonių komanda|Veikiate kaip gerai suderintas mechanizmas.|Patikimumas, bendri tikslai.|Santykiai gali tapti projektu.|Suplanuokite nieko neplanuoti;Paklauskite „kaip jautiesi?“, ne tik „ar padarei?“;Kartu pailsėkite|Kada paskutinį kartą tinginiavome?;Koks mūsų bendras tikslas?
Fejerverkas|Daug jausmų, garso ir šviesos.|Energija, atvirumas, trauka.|Pakilimai ir kritimai vargina.|Susitarkite dėl ginčų taisyklių;Ieškokite ramių malonumų;Miegokite prieš didelius sprendimus|Kas mus uždega?;Kas mus nuramina?
Ramus uostas|Čia saugu, šilta ir tikra.|Stabilumas, švelnumas.|Gali pritrūkti naujumo.|Kartą per mėnesį išbandykite ką nors pirmą kartą;Keiskitės, kas siūlo planą;Flirtuokite ir po daugelio metų|Ko naujo norėtum?;Kas mūsų ramybėje brangiausia?
Romantinė komedija|Juokas jus gelbsti dažniau nei planas.|Lengvumas, žaismė, atsparumas.|Rimtos temos kartais pabėga pro juoką.|Vienam pokalbiui per savaitę palikite rimtą laiką;Juokitės kartu, ne vienas iš kito;Užrašykite geriausius juokelius|Apie ką mes per dažnai juokaujame?;Koks mūsų juokingiausias epizodas?` },
{ id: "spontaniskumas", ic: "balionas", t: "Kiek spontaniškumo yra jūsų gyvenime?", sc: 1, q: `Per pastarąjį mėnesį darėme ką nors pirmą kartą.
Galime per valandą susiruošti ir išvažiuoti.
Kartais keičiame planus vien dėl smagumo.
Nustebiname vienas kitą be progos.
Bandome naują maistą, vietas ar pomėgius.
Netikėtas pasiūlymas mums dažniau džiugina nei gąsdina.
Mokame kvailioti.`, r: `Kalendoriaus žmonės|Tvarka jums duoda ramybę. Nuotykiai kol kas laukia eilėje.|Patikimumas ir aiškumas.|Dienos gali susilieti į vieną.|Suplanuokite spontaniškumą: vienas tuščias vakaras;Meskite monetą dėl vakarienės;Pradėkite nuo dešimties minučių nuotykio|Kokia maža staigmena būtų maloni?;Kas tave gąsdina netikėtumuose?
Lankstus grafikas|Turite rutiną, bet paliekate langą atvirą.|Pusiausvyra.|Kartais idėja lieka idėja.|Įgyvendinkite vieną „kada nors“ per mėnesį;Keiskitės sprendėjo vaidmeniu;Turėkite paruoštą kuprinę|Kurią idėją atidedame per ilgai?;Kas mums trukdo?
Vėjas plaukuose|Gyvenate su „o kodėl gi ne?“|Smalsumas ir drąsa.|Gali pritrūkti poilsio ar biudžeto.|Palikite ramią savaitę po nuotykio;Turėkite nuotykių taupyklę;Pasitikrinkite, ar abu nori|Koks nuotykis buvo geriausias?;Kada reikia sustoti?` },
{ id: "stresas", ic: "g-spa", t: "Kaip elgiatės stresinėse situacijose?", ty: ["kapitonas", "eziukas", "juokdarys", "glebys"], q: `Atšauktas skrydis. Tu|jau skambini ir ieškai kito|nutyli ir žiūri į vieną tašką|sakai: „Na, bent maistas brangus“|apkabini ir sakai „kaip nors“
Per daug darbų|rašai sąrašą|slepiesi po pledu|juokiesi nervingai|ieškai, su kuo pasikalbėti
Partneris įsitempęs. Tu|siūlai planą|duodi erdvės|bandai prajuokinti|prisiglaudi
Tavo kūnas streso metu|negali nustygti|nori miegoti|kalba be perstojo|nori rankos
Po audros|analizuoji|pailsi viena|pasakoji kaip anekdotą|padėkoji už buvimą`, r: `Kapitonė|Kai viskas siūbuoja, tu griebi vairą.|Greitis, aiškumas.|Gali pamiršti savo ir kito jausmus.|Pirma įkvėpk, tada vadovauk;Leisk kitam perimti dalį;Po krizės pailsėk|Kokios pagalbos tau reikia, kai vadovauji?;Ką galiu perimti?
Ežiukas|Susisuki į kamuoliuką ir lauki, kol praeis.|Moki save apsaugoti.|Kitam gali atrodyti, kad jį atstumi.|Pasakyk, kiek laiko reikės;Susitarkite dėl ženklo „man viskas gerai, tik tyliu“;Grįžk pati|Kaip suprasti, kad nori būti viena(s)?;Kas padeda išlįsti?
Juokdarys su širdimi|Humoras yra tavo gelbėjimosi ratas.|Įneši šviesos.|Kartais juokas uždengia baimę.|Po juoko pasakyk ir jausmą;Paklausk, ar dabar metas juokauti;Leisk sau verkti|Ką slepia tavo juokas?;Kada juokas padeda labiausiai?
Glėbys|Ryšys tau yra geriausias vaistas.|Šiluma, palaikymas.|Gali per daug nešti už kitus.|Paprašyk apkabinimo garsiai;Turėk ir savų nusiraminimo būdų;Nespręsk visko už kitą|Koks palaikymas tau veikia?;Kada mano rūpesčio per daug?` },
{ id: "truksta", ic: "i-zvaigzde", t: "Ko labiausiai trūksta jūsų santykiams?", ty: ["laiko", "zaismes", "pokalbiu", "svelnumo", "erdves"], q: `Dažniausias sakinys namuose|„Vėliau, dabar negaliu“|„Kaip visada“|„Nesvarbu, pamiršk“|„Labanakt“ į nugarą|„Kur tu buvai?“
Jei turėtumėte laisvą vakarą|pagaliau būtume kartu|darytume ką nors beprotiško|išsikalbėtume|gulėtume apsikabinę|kiekvienas darytų savo
Labiausiai pasiilgsti|bendrų vakarienių|juoko iki ašarų|ilgų pokalbių|bučinių be priežasties|savo pomėgių ir draugų
Kas vargina labiausiai|tempas|rutina|nutylėjimai|šaltis|nuolatinis buvimas kartu
Jei būtų stebuklas, rytoj|para turėtų 30 valandų|nubustume nežinomame mieste|vienas kitą suprastume iškart|laikytumės už rankų|turėčiau visą dieną sau`, r: `Laiko|Jūs vienas kito nepraradote, tik nesutampa grafikai.|Noras būti kartu yra.|Skubėjimas tampa įpročiu.|Įrašykite pasimatymą kaip svarbų vizitą;Atsisakykite vieno įsipareigojimo;Pusryčiaukite kartu bent kartą per savaitę|Ką galime išbraukti?;Kuri valanda galėtų būti mūsų?
Žaismės|Viskas veikia, tik kažkas išjungė muziką.|Stabilumas jau yra.|Rutina užmigdo smalsumą.|Paleiskite romantikos generatorių;Paskelbkite kvailų vakarienių dieną;Pažaiskite juoko vakarą|Kada paskutinį kartą juokėmės iki ašarų?;Ką norėtum išbandyti?
Pokalbių|Mintys sukasi galvoje, bet neišeina pro duris.|Rūpi vienas kitam.|Spėliojame, užuot klausę.|Dešimt minučių per dieną tik klausykitės;Pradėk sakiniu „man svarbu“;Išbandykite atvirų pokalbių žaidimą|Ką seniai norėjai pasakyti?;Kaip man geriau klausytis?
Švelnumo|Darbai padaryti, o rankos liko tuščios.|Ryšys yra, reikia šilumos.|Atstumas auga tyliai.|Apsikabinkite dvidešimt sekundžių;Prisilieskite praeidami pro šalį;Kalbėkite apie norus be spaudimo|Koks švelnumas tau dabar malonus?;Kas atšaldė?
Erdvės|Kartu gera, bet kiekvienam reikia ir savo oro.|Stiprus prisirišimas.|Kaltė dėl noro pabūti vienam.|Kiekvienam po vakarą sau;Grįžę papasakokite, kas buvo smagu;Erdvė nėra atstūmimas|Kam norėtum daugiau laiko sau?;Kaip suderinti „aš“ ir „mes“?` }
];
const TESTS = T_RAW.map(t => ({ ...t, q: t.q.split("\n").map(l => { const p = l.split("|"); return { q: p[0], o: p.slice(1) }; }), r: (t.r || "").split("\n").filter(Boolean).map(l => { const p = l.split("|"); return { t: p[0], x: p[1], s: p[2], w: p[3], tips: p[4].split(";"), ask: p[5].split(";") }; }) }));
const SCALE4 = ["Visai ne", "Retai", "Dažnai", "Visada"];
