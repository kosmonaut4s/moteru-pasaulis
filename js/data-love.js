/* Poros klausimai: 12 temų, kiekvienoje nuo lengvesnių iki drąsesnių */
const QCATS = { pazink: "Pažink mane geriau", romantika: "Romantiški", juokas: "Juokingi", ateitis: "Apie mūsų ateitį", intymus: "Intymūs 18+", pasitikejimas: "Pasitikėjimas", pavydas: "Pavydas", pirmas: "Pirmasis pasimatymas", prisiminimai: "Bendri prisiminimai", nepatogus: "Nepatogūs, bet įdomūs", svajones: "Fantazijos ir svajonės", nedriso: "Niekada nedrįsome paklausti" };
const Q_RAW = {
pazink: `Kokia mažytė smulkmena pakelia tau nuotaiką per minutę?
Koks kvapas tau iškart primena vaikystę?
Kurį patiekalą galėtum valgyti visą savaitę?
Koks buvo tavo mėgstamiausias žaislas?
Kokią dainą žinai mintinai, bet gėdijiesi prisipažinti?
Ką darai pirmiausia, kai lieki namuose viena(s)?
Kuris metų laikas labiausiai panašus į tave?
Kokio amato ar įgūdžio norėtum išmokti?
Koks tavo tobulas sekmadienio rytas?
Kokią knygą ar filmą galėtum pradėti iš naujo šiandien?
Kas tave ramina, kai diena nesiseka?
Kuo mokykloje norėjai tapti užaugęs?
Kokį komplimentą prisimeni iki šiol?
Kas tau atrodo gražu, nors kiti to nepastebi?
Kokia tavo savybė dažniausiai lieka nepastebėta?
Kurį savo sprendimą vadintum drąsiausiu?
Kas tave išmokė daugiausia apie gyvenimą?
Kokio patarimo gailiesi nepaklausęs?
Kada paskutinį kartą didžiavaisi savimi?
Kas tave greičiausiai išsekina?
Kaip suprasti, kad tau reikia pagalbos, jei pats neprašai?
Kokios šeimos tradicijos niekada nenorėtum prarasti?
Ko vaikystėje tau labiausiai trūko?
Kokia baimė tave lydi ilgiausiai?
Kuo šiandien skiriesi nuo savęs prieš penkerius metus?
Ką apie save supratai per vėlai?
Kokio žmogaus tau labiausiai trūksta?
Kada jautiesi labiausiai savimi?
Ko dar nesi sau atleidęs?
Ką norėtum, kad žmonės apie tave prisimintų?
Kas tavo gyvenime dabar svarbiausia, nors apie tai kalbi retai?`,
romantika: `Koks mažas mano gestas tau atrodo romantiškiausias?
Kurią mūsų dainą įdėtum į filmą apie mus?
Kur norėtum mane pabučiuoti: prie jūros, kalnuose ar virtuvėje?
Koks žodis geriausiai apibūdina mūsų meilę?
Ką pagalvojai šįryt, kai mane pamatei?
Kokį pasimatymą pakartotum rytoj pat?
Kada paskutinį kartą dėl manęs suplazdėjo širdis?
Kokie mano drabužiai tau patinka labiausiai?
Kokį laišką norėtum iš manęs gauti?
Kuri mano šypsena tavo mėgstamiausia?
Kaip atrodytų tobulas vakaras be jokio plano?
Ką labiausiai mėgsti mūsų tyloje?
Kada supratai, kad aš tau rūpiu rimtai?
Kas mūsų kasdienybėje romantiškiau, nei atrodo iš šono?
Kuriuo metu dienos labiausiai manęs pasiilgsti?
Kokį mano įprotį slapta laikai mielu?
Kur nuvežtum mane, jei bilietai būtų nemokami?
Kokius tris žodžius norėtum girdėti dažniau?
Koks prisilietimas tave labiausiai nuramina?
Ką mums reikėtų švęsti dažniau?
Kada su manimi jautiesi saugiausiai?
Kas tave traukė prie manęs pradžioje, o kas dabar?
Kokios romantikos tau trūksta?
Ką apie mus papasakotum anūkams?
Kokį pažadą norėtum man duoti šiandien?
Kada pasijutai mano tikrai išgirsta(s)?
Kaip supranti, kad tave myliu, kai aš tyliu?
Kas mūsų meilėje pasikeitė į gera?
Kurią mūsų akimirką norėtum sustabdyti?
Už ką man dar nepadėkojai?
Ką pasakytum, jei galėtum man parašyti tik vieną sakinį?`,
juokas: `Jei aš būčiau buitinis prietaisas, kuris?
Kurį mano šokio judesį reikėtų uždrausti įstatymu?
Kas iš mūsų pirmas pasiduotų zombių apokalipsėje?
Kokią superherojaus galią turi tavo tinginystė?
Kaip vadintųsi realybės šou apie mus?
Kuris mano patiekalas buvo pavojingiausias?
Jei mūsų šaldytuvas kalbėtų, ką jis apie mus papasakotų?
Kokį garsą skleidžiu miegodama(s)?
Kiek kojinių, tavo nuomone, suvalgė mūsų skalbyklė?
Koks būtų mano oficialus titulas, jei būčiau karalienė ar karalius?
Kokį gyvūną primenu alkana(s)?
Už ką mane pirmiausia išmestų iš viešbučio?
Kuris iš mūsų blogiau suranda daiktus, gulinčius priešais nosį?
Kokia daina skambėtų, man įeinant į kambarį?
Kokį kvailiausią daiktą esame nusipirkę?
Kas laimėtų: aš prieš žąsį ar žąsis prieš mane?
Kokią mano frazę galėtum spausdinti ant marškinėlių?
Kas būtų parašyta tavo naudojimo instrukcijoje?
Kokią profesiją man parinktų mūsų augintinis?
Jei apsikeistume kūnais dienai, ką darytum pirmiausia?
Koks mano pasiteisinimas pats kūrybingiausias?
Kiek laiko išgyventum be mano priminimų?
Ką apie mus galvoja kaimynai?
Kuri mūsų nuotrauka niekada neturi pamatyti dienos šviesos?
Kokią taisyklę įvestum namuose vienai dienai?
Kuo mano logika skiriasi nuo visos žmonijos logikos?
Koks buvo juokingiausias mūsų ginčas?
Kurioje situacijoje vos nesusijuokei, nors reikėjo būti rimtam?
Kokią mano keistenybę pasiimtum į negyvenamą salą?
Kaip atrodytų mūsų pora animaciniame filme?`,
ateitis: `Kur norėtum atostogauti kitais metais?
Kokį naują įprotį galėtume pradėti kartu?
Kaip įsivaizduoji mūsų namus po penkerių metų?
Miestas, kaimas ar namelis prie ežero?
Kokį pomėgį norėtum išbandyti dviese?
Kiek augintinių yra per daug?
Kokią tradiciją galėtume sukurti tik mums?
Kam pirmiausia taupytume?
Kaip norėtum švęsti mūsų kitą sukaktį?
Ko norėtum, kad būtų mažiau mūsų kasdienybėje?
Kaip atrodytų tavo svajonių darbas ir mano vieta šalia?
Ką turėtume padaryti dar šiais metais?
Koks mūsų bendras projektas tave džiugintų?
Kaip įsivaizduoji mus septyniasdešimties?
Kokio nuotykio dar bijai, bet nori?
Ką galvoji apie vaikus: ar, kada, kiek?
Kaip norėtum dalytis namų darbais ateityje?
Kaip spręstume, jei vienas gautų darbą kitoje šalyje?
Kokia pinigų tvarka tau atrodytų sąžininga?
Kokį vaidmenį mūsų gyvenime turėtų turėti tėvai?
Ko nenorėtum pakartoti iš savo tėvų santykių?
Ką norėtum perimti iš savo tėvų santykių?
Kaip rūpintumės vienas kitu, jei vienas rimtai susirgtų?
Kas tau reikštų „gerai pragyventas gyvenimas“?
Kokių kompromisų dėl ateities nenorėtum daryti?
Kas tave neramina, kai galvoji apie mūsų ateitį?
Kaip suprastume, kad mums reikia pagalbos iš šalies?
Ką turime išspręsti, kol tai dar maža problema?
Kokios svajonės atsisakei ir ar tikrai nori ją palikti?
Kokie norėtume būti po dešimties metų?
Kokį klausimą apie ateitį mums dar per anksti užduoti?`,
intymus: `Kokia aplinka tau padeda atsipalaiduoti ir priartėti?
Kuris bučinys tau labiausiai įsiminė?
Šviesa, prieblanda ar visiška tamsa?
Rytas, vakaras ar netikėta popietė?
Kas tau svarbiau pradžioje: žodžiai, prisilietimai ar ramybė?
Kokia muzika tinka mūsų vakarui?
Kur tau maloniausia būti glamonėjamai (glamonėjamam)?
Koks komplimentas apie tavo kūną tau būtų malonus?
Kas tau greičiausiai išjungia nuotaiką?
Kaip man suprasti, kad nori artumo?
Kaip tau lengviausia pasakyti „šiandien ne“?
Ko norėtum daugiau: lėtumo, žaismės ar iniciatyvos?
Kada jautiesi geidžiama(s)?
Ką mums sekasi daryti geriausiai?
Ko norėtum dažniau, bet neprašai?
Kas tau padeda jaustis saugiai?
Kaip dažnai artumo norėtum idealiu atveju?
Ką galėtume daryti, kai norai nesutampa?
Koks žodis ar ženklas mums reikštų „sustokime“?
Kaip tau patinka būti priglaustai (priglaustam) po visko?
Ar yra kažkas, ko nebenori daryti?
Ką norėtum išbandyti pirmą kartą?
Kokia fantazija turi likti tik fantazija?
Kada mūsų artumas tau buvo gražiausias?
Kas tau kelia nerimą dėl kūno ar intymumo?
Ką norėtum, kad apie tavo malonumą geriau suprasčiau?
Ar kada sutikai, nors nenorėjai, ir kaip tai pakeisti?
Kaip pasikeitė tavo norai per pastaruosius metus?
Ko išmokai apie save per mūsų artumą?
Kokio pokalbio apie seksą mes vis vengiame?`,
pasitikejimas: `Kokį mažą reikalą man patikėtum užmerktomis akimis?
Kada pirmą kartą pajutai, kad gali manimi pasikliauti?
Kam pirmiausia skambini, kai nutinka bėda?
Kas tau reiškia laikytis žodžio?
Kokį mano pažadą prisimeni geriausiai?
Kada man lengviausia tau pasakyti tiesą?
Kokia informacija apie mus turėtų likti tik tarp mūsų?
Kaip supranti, kad žmogus su tavimi atviras?
Kas svarbiau: tiesa iškart ar tiesa švelniai?
Ką apie mane pasakoji savo draugams?
Ar jautiesi galinti (galintis) man paskambinti trečią nakties?
Kokia balta melagystė tau dar priimtina?
Kaip reaguoju, kai pasakai man nemalonią tiesą?
Kada tau sunku manęs paprašyti pagalbos?
Kas tau padeda vėl pasitikėti po nusivylimo?
Kokio mano pažado vis dar lauki?
Ar jautiesi laisva (laisvas) turėti savo erdvę?
Kaip vertini telefonų ir slaptažodžių privatumą?
Kada pasijutai mano palaikoma(s) prieš kitus?
Kas galėtų sustiprinti tavo pasitikėjimą manimi?
Ar yra tema, kurios bijai su manimi pradėti?
Ką nutylėjai, kad manęs neįskaudintum?
Kada tavo pasitikėjimas manimi susvyravo?
Ką darytum, jei sužinotum, kad kažką nuo tavęs slepiu?
Kaip tavo praeitis veikia pasitikėjimą dabar?
Kas tau būtų neatleistina?
Ką reiškia tikras atsiprašymas?
Ar jautiesi su manimi emociškai saugi (saugus)?
Kuo dar norėtum su manimi pasidalyti?
Kokios tiesos mums abiem reikėtų?
Ką galiu padaryti šią savaitę, kad manimi pasitikėtum labiau?`,
pavydas: `Ar kada pavydėjai manęs mano telefonui?
Kuriam filmo herojui galėtum manęs pavydėti?
Kaip atrodai, kai pavydi, bet apsimeti, kad ne?
Ar pavydas tau yra meilės ženklas, ar nerimas?
Kokia situacija tau buvo nemaloni, nors nieko nesakei?
Kaip vertini draugystę su buvusiais?
Kiek dėmesio kitiems tau atrodo per daug?
Ar tau svarbu žinoti, su kuo bendrauju?
Ką manai apie „patinka“ paspaudimus socialiniuose tinkluose?
Kaip norėtum, kad elgčiausi, kai jautiesi nejaukiai?
Kada pavydėjai mano laiko, ne žmonių?
Kuo savo gyvenime pavydi kitoms poroms?
Kaip supranti flirtą: kur jis prasideda?
Ar pavydėjai mano sėkmės?
Kas tavo vaikystėje ar praeityje išmokė pavydėti?
Kaip atskiri nuojautą nuo nesaugumo?
Kokie mano žodžiai tave nuramina?
Kokio mano elgesio reikėtų, kad nerimautum mažiau?
Kada tavo pavydas buvo nepagrįstas?
Kada jis buvo pagrįstas?
Kaip galime kalbėti apie pavydą be kaltinimų?
Kokios ribos su kitais žmonėmis tau svarbios?
Ar jautiesi mano gyvenime pirmoje vietoje?
Ko bijai labiausiai: prarasti mane ar būti palyginta(s)?
Ar kada tikrinai mano telefoną ir kodėl?
Kaip elgtis, kad pavydas netaptų kontrole?
Ką darytum, jei pajustum simpatiją kitam žmogui?
Ar norėtum, kad apie tokią simpatiją tau pasakyčiau?
Kas mūsų santykiuose tau duoda tikrumo?
Kokios paramos tau reikia tavo savivertei?`,
pirmas: `Ką vilkėjau per pirmąjį pasimatymą?
Apie ką pagalvojai mane pamatęs pirmą kartą?
Kiek laiko ruošeisi?
Kas buvo nejaukiausia?
Ką tada valgėme ar gėrėme?
Ar pasakojai draugams, ir ką tiksliai?
Kas tave labiausiai nustebino?
Ar bandei pasirodyti kitokia (kitoks), nei esi?
Kuri mano frazė įsiminė?
Kada supratai, kad norėsi antro pasimatymo?
Kas vos nesugadino vakaro?
Kaip atsisveikinome?
Ką galvojai grįždama(s) namo?
Kiek laukei prieš parašydama(s) žinutę?
Ką pakeistum, jei galėtum pakartoti?
Ko bijojai labiausiai?
Kas suteikė drąsos ateiti?
Kokį melą ar pagražinimą tada pasakei?
Ką tada apie mane supratai neteisingai?
Koks buvo pirmas mūsų bučinys tavo akimis?
Kas tave tada traukė, o kas atrodė keista?
Kada pirmą kartą pasijutai su manimi laisvai?
Kuri vieta tau iki šiol primena mūsų pradžią?
Kaip pakviestum mane į pirmą pasimatymą šiandien?
Kokį klausimą norėjai užduoti, bet nedrįsai?
Ką apie mane papasakojai savo šeimai?
Kada pirmą kartą pagalvojai „tai rimta“?
Ko iš to laiko dabar pasiilgsti?
Ką patartum tiems mums, sėdintiems prie pirmo staliuko?
Ar šiandien mane pasirinktum iš naujo ir už ką?`,
prisiminimai: `Kokia mūsų kelionė buvo smagiausia?
Kurį mūsų juoką prisimeni iki šiol?
Kokia buvo geriausia mūsų vakarienė?
Kokia dovana iš manęs tau brangiausia?
Kada kartu labiausiai sušlapome, pasiklydome ar pavėlavome?
Kokį mūsų vakarą namuose norėtum pakartoti?
Kuri mūsų nuotrauka tavo mėgstamiausia?
Kada kartu šokome?
Kokį kvapą sieji su mumis?
Koks buvo mūsų keisčiausias savaitgalis?
Kokia šventė pavyko geriausiai?
Kada mane pamatei ir pagalvojai: „Oho“?
Kas mus sujuokino netinkamiausiu metu?
Ką mes kartu išmokome?
Kokią kliūtį įveikėme geriau, nei tikėjaisi?
Kada mano palaikymas tau buvo svarbiausias?
Koks buvo mūsų pirmas rimtas pokalbis?
Kuris mūsų ginčas baigėsi geriausiai?
Kada kartu verkėme?
Kokią smulkmeną prisimeni tu, o aš turbūt pamiršau?
Kuriais metais mums buvo lengviausia?
Kuriais metais mums buvo sunkiausia?
Kas mus tada išlaikė kartu?
Kokį prisiminimą norėtum išsaugoti užrašytą?
Dėl ko norėtum atsiprašyti po laiko?
Už kurį mano poelgį esi dėkinga(s) iki šiandien?
Kada pasijutai mūsų namuose tikrai namuose?
Koks mūsų laikas tau atrodo neįvertintas?
Ką pasakytum mums iš praėjusių metų?
Kokį prisiminimą norėtum sukurti šį mėnesį?`,
nepatogus: `Kuris mano įprotis tave erzina labiausiai?
Kokia mano dovana tau nepatiko?
Ar kada apsimetei, kad miegi?
Ką mano garderobe slapta išmestum?
Kuris mano draugas tau sunkiausiai virškinamas?
Kiek iš tiesų kainavo tas daiktas?
Ką suvalgei ir nukreipei kaltę kitur?
Kada man melavai, kad viskas gerai?
Ką apie mano maistą iki šiol nutyli?
Kokią mano istoriją girdėjai per daug kartų?
Kada tau buvo dėl manęs gėda?
Kada tau buvo gėda dėl savęs prieš mane?
Ką manai apie mano elgesį su pinigais?
Kuris namų darbas pasidalytas neteisingai?
Ką galvoji apie mano santykius su mama ar tėčiu?
Kada jautiesi mano kritikuojama(s)?
Kokios temos vengi, nes žinai mano atsakymą?
Kada su manimi jautiesi vieniša(s)?
Ar kada galvojai apie išsiskyrimą ir kas pasikeitė?
Kuo esu panaši (panašus) į žmogų, kuris tave įskaudino?
Ką darau, kad laimėčiau ginčą nesąžiningai?
Ką darai tu, kad laimėtum ginčą nesąžiningai?
Kokio mano atsiprašymo vis dar trūksta?
Ką norėtum, kad padaryčiau be priminimo?
Ar palygini mane su kitais?
Kokia mano ambicija tau kelia nerimą?
Kur mūsų santykiuose duodi daugiau, nei gauni?
Kur gauni daugiau, nei duodi?
Ką turėčiau žinoti, bet bijai mano reakcijos?
Jei nieko nekeistume, kas mūsų laukia po metų?`,
svajones: `Jei rytoj laimėtume milijoną, ką darytume iki pietų?
Kurioje epochoje norėtum su manimi pagyventi?
Kokį namą pastatytum be jokio biudžeto?
Kokioje saloje mus kas nors ras po mėnesio?
Kokią kavinę ar verslą atidarytume dviese?
Kuriame filme norėtum, kad būtume pagrindiniai herojai?
Kokią vieną supergalią pasidalytume?
Su kuo iš garsių žmonių pavakarieniautume?
Kokį talentą norėtum gauti per naktį?
Kaip atrodytų tavo tobula laisva diena be jokių pareigų?
Jei galėtume metus nedirbti, kur nuvažiuotume?
Kokį instrumentą grotum mano gimtadienį?
Kokią knygą apie mus parašytum?
Ką darytum, jei niekas tavęs nevertintų?
Kokia keista svajonė tau vis grįžta?
Kokį sapną apie mane prisimeni?
Kokį vaidmenį norėtum suvaidinti vienam vakarui?
Kur slapta norėtum pasibučiuoti?
Kokį pasimatymą surengtum, jei viskas būtų įmanoma?
Kokia tavo drąsiausia svajonė, kurią galime pradėti jau šį mėnesį?
Kokią savo versiją norėtum sutikti po dešimties metų?
Ką darytum, jei žinotum, kad nepavyks suklysti?
Kokio gyvenimo tau pavydi tavo vaikystės aš?
Kokią svajonę man papasakoji pirmam?
Kuri mano svajonė tau atrodo graži, nors ir neįprasta?
Ko norėtum paprašyti auksinės žuvelės apie mus?
Kokia svajonė tau atrodo „per didelė“ garsiai pasakyti?
Ką mums reikėtų paleisti, kad svajonei atsirastų vietos?
Kaip galiu padėti tavo svajonei šią savaitę?
Kaip atrodo mūsų laimė, jei niekas jos nemato?`,
nedriso: `Ką pagalvojai apie mano šeimą per pirmą susitikimą?
Kokį mano slapyvardį vartoji galvoje?
Ko iš tikrųjų nenori per savo gimtadienį?
Ar tau patinka, kaip kvepiu?
Kiek kartų per dieną apie mane pagalvoji?
Kokį komplimentą norėtum gauti, bet niekada nesakai?
Ką apie mane papasakotum mano nepažįstančiam žmogui bare?
Kas tau mano kūne gražiausia?
Kurią mano nuomonę laikai visišku kliedesiu?
Ar kada skaitei mūsų senas žinutes ir ką jautei?
Ką darytum kitaip, jei susitiktume šiandien?
Kada paskutinį kartą dėl manęs verkei?
Kada paskutinį kartą dėl manęs verkei iš laimės?
Ko manęs klausi mintyse, bet ne garsiai?
Kuo aš tau nusileidžiu, o tu tai pastebi ir tyli?
Kada jauti, kad manęs neverta(s)?
Ar yra kas nors, ką man atleidai, bet nepamiršai?
Ko labiausiai bijai mums?
Ar myli mane taip pat, kaip pradžioje, ar kitaip?
Kas tave laiko su manimi sunkiomis dienomis?
Kokią mano žaizdą matai, nors aš jos nepripažįstu?
Kokios pagalbos iš manęs gėdijiesi paprašyti?
Ką norėtum išgirsti iš manęs bent kartą gyvenime?
Jei žinotum, kad pyksiu tik minutę, ką man pasakytum?
Kas mūsų santykiuose tau yra šventa?
Ko niekada nenorėtum manyje pakeisti?
Kada pasijutai mano pasirinkta(s)?
Kaip norėtum, kad tave mylėčiau senatvėje?
Ką turėtume pasakyti vienas kitam šiandien, o ne kada nors?
Kas liko nepasakyta?
Ko norėtum, kad manęs klausinėčiau dažniau?`
};
const QS = Object.entries(Q_RAW).flatMap(([c, s]) => { const l = s.split("\n").map(x => x.trim()); return l.map((t, i) => ({ id: c + i, c, t, lv: 1 + Math.floor(i / l.length * 3) })); });
const QMODES = [
 { id: "greit", t: "5 minučių žaidimas", p: "Laikrodis tiksi. Atsakykite į kuo daugiau klausimų.", c: ["pazink", "juokas", "svajones", "pirmas"], lv: 2, n: 40, min: 5 },
 { id: "vakaras", t: "Romantiškas vakaras", p: "Dešimt švelnių klausimų. Žvakės pageidautinos.", c: ["romantika", "prisiminimai", "pirmas"], lv: 3, n: 10 },
 { id: "naujo", t: "Pažinkime vienas kitą iš naujo", p: "Net jei kartu jau dvidešimt metų.", c: ["pazink", "svajones", "ateitis"], lv: 3, n: 12 },
 { id: "juokas", t: "Juoko vakaras", p: "Rimti veidai draudžiami.", c: ["juokas"], lv: 3, n: 10 },
 { id: "atviri", t: "Atviri pokalbiai", p: "Lėtai, be kaltinimų. Praleisti galima bet ką.", c: ["pasitikejimas", "pavydas", "nepatogus", "nedriso"], lv: 3, n: 8 },
 { id: "suauge", t: "Tik suaugusiems 18+", p: "Apie artumą, norus ir ribas.", c: ["intymus"], lv: 3, n: 10, x: 1 } ];
const QSETS = [["Sukaktis", ["prisiminimai", "romantika", "pirmas"]], ["Ilga kelionė", ["juokas", "svajones", "pazink"]], ["Lietinga diena", ["pazink", "prisiminimai"]], ["Naujieji metai", ["ateitis", "svajones"]], ["Po ginčo", ["pasitikejimas", "romantika"]], ["Pirmi mėnesiai kartu", ["pazink", "pirmas", "juokas"]]];

/* 30 dienų iššūkis */
const CH30 = `Pasakyk tris dalykus, kuriuos vertini partneryje.
Kartu išbandykite naują receptą.
Papasakokite vienas kitam juokingiausią prisiminimą.
Praleiskite 30 minučių be telefonų.
Suplanuokite netikėtą pasimatymą.
Užduokite vienas kitam tris nepatogius klausimus.
Sukurkite bendrą svajonių sąrašą.
Parašyk raštelį ir paslėpk ten, kur partneris jį ras.
Apsikabinkite dvidešimt sekundžių. Skaičiuoti tyliai.
Pasikeiskite namų darbais vienai dienai.
Pasivaikščiokite maršrutu, kuriuo dar nėjote.
Sudarykite savo dainų sąrašą iš dešimties dainų.
Paklausk: „Kaip galiu tau šiandien padėti?“ Ir padėk.
Pažiūrėkite senas nuotraukas ir išrinkite tris geriausias.
Pusvalandį darykite tai, kas patinka partneriui.
Pagirk partnerį kitų akivaizdoje.
Pavakarieniaukite prie žvakių, net jei tai koldūnai.
Pasakykite vienas kitam, ko šią savaitę trūko.
Išmokykite vienas kitą po vieną dalyką.
Pašokite virtuvėje vieną dainą iki galo.
Parašykite po žinutę, kurią galėtumėte siųsti pirmą mėnesį.
Vieną vakarą neaptarinėkite darbo ir pinigų.
Masažuokite vienas kitam pečius po penkias minutes.
Kartu sutvarkykite vieną stalčių. Taip, tą.
Prisiminkite pirmąjį pasimatymą ir papasakokite savo versijas.
Atsiprašyk už vieną smulkmeną, kuri vis dar kabo ore.
Suplanuokite vieną dieną kitam mėnesiui tik jums dviem.
Padarykite bendrą nuotrauką be jokio pasiruošimo.
Kiekvienas pasakykite, kuo didžiuojatės mūsų poroje.
Atšvęskite! Pakartokite tą iššūkį, kuris patiko labiausiai.`.split("\n");

/* Romantikos planai: biudžetas 0–2, laikas 1–3 (iki 1 val., vakaras, pusė dienos), nuotaika, namie, romantikos lygis 1–3 | priemonės | žingsniai */
const PLANS = `Pasimatymas ant grindų|0|2|rami|1|3|antklodė, pagalvės, žvakės ar lemputė, užkandžiai|Patieskite antklodę svetainėje. Išjunkite didžiąją šviesą ir telefonus. Atneškite tai, kas skanu iš namų. Užduokite po penkis klausimus iš klausimų žaidimo. Pabaigai viena lėta daina.
Virtuvės restoranas|1|2|zaisminga|1|2|produktai vienam patiekalui, popieriaus lapas meniu|Vienas šiandien virėjas, kitas padavėjas. Parašykite juokingą meniu ranka. Gaminkite kartu, bet ginčytis draudžia taisyklės. Patiekite kaip restorane. Pabaigoje palikite atsiliepimą žvaigždutėmis.
Filmų vakaras su bilietais|0|2|rami|1|1|popierius, spragėsiai, pledas|Nupieškite du bilietus. Kiekvienas pasiūlo po tris filmus. Mesti monetą sprendimui. Pertraukoje arbata ir aptarimas. Po filmo papasakokite, kokia būtų jūsų pabaiga.
Masažo vakaras|0|1|rami|1|3|rankšluostis, aliejus ar kremas, rami muzika|Sušildykite kambarį ir rankas. Pasirinkite vietą: pečiai, pėdos ar nugara. Dešimt minučių vienam, dešimt kitam. Klauskite, ar stipriau, ar švelniau. Baikite apsikabinimu, be jokių lūkesčių.
Laiškas partneriui|0|1|svelni|1|3|popierius, vokas, rašiklis|Pradėkite nuo prisiminimo. Parašykite tris dalykus, už kuriuos dėkojate. Pridėkite vieną norą ateičiai. Įdėkite į voką. Perskaitykite garsiai arba palikite po pagalve.
Žvaigždžių medžioklė|0|2|nuotykiai|0|3|šiltas pledas, termosas, žibintuvėlis|Pasitikrinkite, ar giedra. Raskite vietą be šviesų. Išvirkite arbatos į termosą. Suraskite tris žvaigždynus arba juos sugalvokite. Sugalvokite po vieną norą.
Piknikas be progos|1|3|nuotykiai|0|2|pledas, sumuštiniai, vaisiai, gėrimas|Išsirinkite parką ar paežerę. Kiekvienas įdeda po vieną slaptą užkandį. Telefonus palikite krepšyje. Žaiskite „tiesa ar melas“ apie vaikystę. Grįždami suraskite po gražų lapą ar akmenuką.
Piknikas svetainėje|0|1|zaisminga|1|1|staltiesė, užkandžiai, paukščių garsai|Už lango lyja? Puiku. Patieskite staltiesę ant grindų. Įjunkite miško garsus. Valgykite rankomis. Gyvūnus vaidinkite patys.
Netikėtas pasimatymas po darbo|1|2|zaisminga|0|2|žinutė su adresu, jauki kavinė|Rytą atsiųskite tik laiką ir vietą. Ateikite taip, lyg susitiktumėte pirmą kartą. Prisistatykite iš naujo. Užsisakykite desertą anksčiau už vakarienę. Namo grįžkite susikibę rankomis.
Turistai savo mieste|0|3|nuotykiai|0|1|patogūs batai, 5 klausimai apie miestą|Išsirinkite rajoną, kuriame retai lankotės. Eikite be žemėlapio pusvalandį. Nusifotografuokite prie keisčiausio pastato. Raskite geriausią suoliuką. Išrinkite dienos atradimą.
Pusryčiai vakare|0|1|zaisminga|1|1|kiaušiniai, miltai, uogienė|Apsivilkite pižamas. Kepkite blynus. Uogiene pieškite portretus. Balsuokite, kieno gražesnis. Indus plaukite kartu su muzika.
Šokių pamoka namuose|0|1|zaisminga|1|2|muzika, laisvas grindų plotas|Pastumkite stalą. Raskite pamoką internete arba improvizuokite. Pirmą dainą veda vienas, antrą kitas. Mindžioti kojas leidžiama. Paskutinė daina lėta.
Vonios ritualas|0|1|rami|1|3|vonios druska ar putos, žvakė, vanduo atsigerti|Prileiskite šiltos, ne karštos vonios. Uždekite žvakę saugioje vietoje. Paruoškite rankšluosčius. Kalbėkitės tik apie malonius dalykus. Baikite arbata ir chalatais.
Knygyno misija|1|2|rami|0|2|knygynas, sąlyga iki 10 eurų|Skirkite 20 minučių. Kiekvienas parenka knygą kitam. Paaiškinkite savo pasirinkimą. Išgerkite kavos ir perskaitykite po pirmą puslapį. Namuose apsikeiskite po mėnesio.
Maža staigmena kišenėje|0|1|svelni|1|2|lapelis, saldainis|Parašykite vieną sakinį. Suvyniokite su saldainiu. Paslėpkite rankinėje ar striukėje. Nieko nesakykite. Laukite skambučio.
Pajūrio pabėgimas|2|3|nuotykiai|0|3|šilti drabužiai, termosas, mašina ar bilietai|Išvažiuokite anksti. Eikite palei jūrą tylėdami dešimt minučių. Suraskite po akmenuką kitam. Papietaukite ten, kur pilna vietinių. Grįždami klausykitės savo dainų sąrašo.
Vakarienė užrištomis akimis|1|2|zaisminga|1|2|šalikas, šeši nedideli kąsneliai|Paklauskite apie alergijas ir nemėgstamus produktus. Paruoškite kąsnelius. Paeiliui ragaukite užrištomis akimis. Spėkite, kas tai. Laimėtojas renkasi desertą.
Savaitgalis be planų|0|3|rami|1|2|maistas dviem dienoms, išjungti pranešimai|Iš anksto apsipirkite. Išjunkite darbo pranešimus. Leiskite sau išsimiegoti. Kas dvi valandas vienas pasiūlo, ką veikti. Sekmadienį užrašykite, kas patiko labiausiai.
Keramika ar tapyba dviem|2|2|zaisminga|0|2|vieta dirbtuvėse arba dažai namuose|Užsiregistruokite į užsiėmimą. Kurkite dovaną kitam slapta. Nekomentuokite, kas tai turėtų būti. Apsikeiskite darbais. Raskite jiems garbingą vietą.
Nakvynė kitur|2|3|nuotykiai|0|3|rezervacija, mažas lagaminas|Išsirinkite vietą iki valandos kelio. Telefone įjunkite netrukdymo režimą. Pasivaikščiokite prieš vakarienę. Papusryčiaukite lėtai. Pažadėkite pakartoti kitą sezoną.
Laiko kapsulė|0|1|svelni|1|3|dėžutė, lapeliai, nuotrauka|Parašykite po laišką sau po metų. Įdėkite nuotrauką. Pridėkite šios dienos smulkmeną. Užklijuokite ir užrašykite datą. Pasižymėkite priminimą.
Žaidimų turnyras|0|2|zaisminga|1|1|kortos ar stalo žaidimas, prizas|Sutarkite tris žaidimus. Prizas: pralaimėjęs verda rytinę kavą. Kiekvienam raundui kita muzika. Sukčiauti draudžiama, juoktis privaloma. Apdovanojimas ant kėdės.
Čiuožykla ar rogutės|1|2|nuotykiai|0|2|šiltos pirštinės, karštas gėrimas|Pasitikrinkite darbo laiką. Laikykitės už rankų dėl saugumo. Suskaičiuokite kritimus. Karštas šokoladas nugalėtojams, t. y. abiem. Namuose sušildykite kojas.
Dėkingumo vakaras|0|1|svelni|1|2|dvi stiklinės, lapeliai|Atsisėskite vienas priešais kitą. Paeiliui sakykite, už ką dėkojate. Klausytojas atsako tik „ačiū“. Gražiausią sakinį užrašykite. Pakabinkite ant šaldytuvo.
Vakaro ratas aplink kvartalą|0|1|rami|0|2|patogūs batai, viena bendra kišenė rankoms|Išeikite be tikslo. Eikite susikibę už rankų. Kiekvienas papasakokite geriausią dienos minutę. Suraskite gražiausią apšviestą langą. Grįžę išgerkite arbatos.
Suoliuko pasimatymas|0|1|zaisminga|0|1|termosas, du puodeliai, sausainiai|Raskite suoliuką su vaizdu. Apsimeskite, kad ką tik susipažinote. Kurkite istorijas praeiviams. Pasidalykite paskutiniu sausainiu. Suteikite suoliukui vardą.`.split("\n").map(l => { const p = l.split("|"); return { t: p[0], b: +p[1], l: +p[2], n: p[3], h: +p[4], r: +p[5], it: p[6].split(", "), st: p[7].match(/[^.!?]+[.!?]+/g).map(x => x.trim()) }; });
const PMOOD = { rami: "Rami", zaisminga: "Žaisminga", svelni: "Švelni", nuotykiai: "Norisi nuotykių" };

/* Žinutės: rūšys × tonas */
const MTYPES = { romantiska: "Romantiška", flirtas: "Flirtuojanti", rytas: "Labas rytas", naktis: "Labos nakties", atsiprasau: "Atsiprašymas", myliu: "Meilės prisipažinimas", juokinga: "Juokinga", staigmena: "Netikėta staigmena", poginco: "Po ginčo", svelni: "Švelni intymi" };
const MTONE = { svelnus: "Švelnus", zaismingas: "Žaismingas", drasus: "Tiesus" };
const MOPEN = { svelnus: ["{v}, širdele,", "Mano {v},", "{v}, brangus žmogau,", "Sveikas, mano ramybe,"], zaismingas: ["Ei, {v}!", "{v}, dėmesio, svarbus pranešimas:", "Labas, {v}, mano mėgstamiausias trukdi!", "{v}, prašau atsisėsti ir perskaityti:"], drasus: ["{v},", "{v}, sakau tiesiai:", "{v}, noriu, kad žinotum:", "{v}, be įžangų:"] };
const MEND = { svelnus: ["Apkabinu.", "Tavo {a}.", "Galvoju apie tave.", "Saugok save dėl manęs."], zaismingas: ["Atsakymo laukiu per 3–5 bučinius.", "Pasirašo {a}, tavo gerbėjų klubo pirmininkė.", "Žinutė susinaikins, jei neapkabinsi.", "Su pagarba ir trupučiu įžūlumo, {a}."], drasus: ["Tavo {a}.", "Tiek. Ir tai tiesa.", "Pasikalbam vakare.", "{a}"] };
const MBODY = {
romantiska: ["šiandien pamačiau gražų dangų ir pirma mintis buvo parodyti jį tau.", "su tavimi net eilė prie kasos tampa pasimatymu.", "pasaulis triukšmingas, o tu esi vieta, kur man tylu ir gera.", "kiekvieną kartą, kai sakai mano vardą, diena truputį pašviesėja.", "norėčiau dar daug paprastų vakarų. Visų su tavimi.", "tu esi mano mėgstamiausias „pagaliau namie“."],
flirtas: ["ar žinai, kad šiandien atrodai pavojingai gerai? Net nemačius žinau.", "turiu planą vakarui. Jame esi tu, aš ir labai mažai kalbų apie darbą.", "jei gražumas būtų baudžiamas, tau jau rašytų trečią baudą.", "tavo šypsena man vis dar gadina susikaupimą.", "noriu dviejų dalykų: kavos ir tavęs. Kava gali palaukti.", "skelbiu konkursą dėl mano dėmesio. Tu vienintelis finalininkas."],
rytas: ["labas rytas. Tegul kava būna stipri, o žmonės mandagūs.", "atsibudau ir iškart nusišypsojau. Kaltas tu.", "šiandien tau viskas pavyks. O jei ne, vakare apkabinsiu.", "labas rytas žmogui, kuris vagia antklodę ir širdį.", "pradėk dieną lėtai. Pasaulis spės.", "pirmoji šios dienos mintis buvo tu. Antroji – pusryčiai. Garbingas pralaimėjimas."],
naktis: ["labos nakties. Šiandien padarei pakankamai.", "užmerk akis, visa kita palauks iki ryto.", "norėčiau būti tavo pagalvė. Nors ji turbūt girdi daug knarkimo.", "tegul susapnuoji ką nors gražaus. Galiu būti aš, jei netrukdysiu.", "ačiū už šiandieną. Net už paprastas jos dalis.", "ilsėkis. Rytoj pasaulis vėl gaus tave, o šiąnakt priklausai pledui."],
atsiprasau: ["atsiprašau. Pasakiau per aštriai ir tau skaudėjo.", "klydau. Turėjau pirma išklausyti, o tik tada kalbėti.", "man gaila dėl to, kaip pasielgiau. Noriu tai pataisyti, ne pasiteisinti.", "atsiprašau, kad palikau tave vieną su tuo jausmu. Pasakyk, ko tau dabar reikia.", "mano nuovargis paaiškina, bet nepateisina. Atsiprašau.", "nenoriu laimėti ginčo. Noriu, kad mums vėl būtų gera."],
myliu: ["myliu tave. Ne dėl progos, tiesiog antradienis.", "myliu ir tavo stipriąsias dienas, ir tas, kai nori tik tylos.", "renkuosi tave. Ir rytoj rinksiuosi.", "su tavimi esu labiau savimi. Tai didžiausia dovana.", "jei reikėtų pradėti iš naujo, ieškočiau tavęs anksčiau.", "tu nesi mano pusė. Esi visas žmogus, šalia kurio noriu būti."],
juokinga: ["myliu tave labiau už bulvytes. Prašau neprašyti įrodymų restorane.", "radau tavo kojinę. Antros ieško specialus būrys.", "pranešu: šaldytuve buvo pyragas. Buvo.", "mūsų santykiai kaip belaidis ryšys: kartais stringa, bet be tavęs neveikiu.", "jei grįši su šokoladu, apsimesiu, kad pasiilgau tavęs, o ne jo.", "skelbiu tave savaitės darbuotoju. Prizas – išnešti šiukšles."],
staigmena: ["šįvakar nieko neplanuok. Viską jau sugalvojau aš.", "patikrink striukės kišenę.", "penktadienį 19 valandą būk alkanas ir smalsus. Daugiau nesakysiu.", "namuose tavęs laukia kažkas mažo. Ne, ne sąskaita.", "šiandien indus plaunu aš. Tai ne pokštas.", "turiu du bilietus į vietą, kurią minėjai vieną kartą. Aš klausiausi."],
poginco: ["ar galime pradėti pokalbį iš naujo, lėčiau?", "vis dar šiek tiek pykstu, bet myliu labiau.", "man svarbu suprasti tave. Papasakok dar kartą, aš tik klausysiu.", "mes vienoje komandoje, net kai žaidžiam prastai.", "ačiū, kad pasakei, nors buvo sunku. Pagalvojau apie tai.", "siūlau paliaubas: arbata, dvi kėdės ir jokio „tu visada“."],
svelni: ["ilgiuosi tavo rankų ant savo pečių.", "šįvakar noriu būti arti. Lėtai, ramiai, be skubėjimo.", "prisiminiau tavo kvapą ir nebeprisiminiau, ką dirbau.", "norėčiau užmigti ant tavo peties. O gal ir neiškart užmigti.", "man gera, kai klausi, kaip man gera.", "vakare noriu ilgo bučinio. Jei ir tu nori." ]
};

/* Meilės kalbos */
const LANGS = {
 zodziai: ["Palaikymo žodžiai", "Tau svarbu išgirsti: „didžiuojuosi tavimi“, „ačiū“, „man su tavimi gera“.", ["Pasakyk vieną konkretų komplimentą per dieną.", "Parašyk raštelį ar žinutę be progos.", "Pagirk prie kitų žmonių.", "Ginčo metu saugokis žodžių „visada“ ir „niekada“."]],
 laikas: ["Kokybiškas laikas", "Tau svarbus tikras dėmesys: kai kitas žmogus yra čia, o ne telefone.", ["Skirkite 20 minučių per dieną be ekranų.", "Suplanuokite vieną vakarą per savaitę.", "Klausydamasis užduok dar vieną klausimą.", "Darykite kartu ir nuobodžius darbus."]],
 dovanos: ["Dovanos", "Tau svarbi mintis, kad apie tave pagalvojo. Kaina čia mažai reiškia.", ["Parnešk mėgstamą užkandį.", "Užsirašyk, ką partneris mini prabėgomis.", "Įteik ką nors be progos.", "Išsaugok ženklus: bilietą, akmenuką, nuotrauką."]],
 darbai: ["Pagalba ir darbai", "Tau meilė matoma veiksmuose: išvirta arbata, sutvarkytas reikalas.", ["Paklausk: „Ką galiu nuimti nuo tavo pečių?“", "Padaryk vieną darbą be priminimo.", "Ištesėk mažus pažadus.", "Pagalba neturi tapti sąskaita."]],
 artumas: ["Fizinis artumas", "Tau svarbūs apkabinimai, susikibusios rankos, petys šalia. Tai nebūtinai seksas.", ["Apkabink sveikindamasis ir atsisveikindamas.", "Eidami laikykitės už rankų.", "Paklausk, koks prisilietimas dabar malonus.", "Gerbk, kai kitas nori erdvės."]]
};
