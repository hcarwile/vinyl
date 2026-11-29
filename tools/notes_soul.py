# Orange section notes. Keys = record ids from common.py
NOTES = {}
def N(i, **k): NOTES[i] = k

N("the-isley-brothers-the-heat-is-on", label="T-Neck", moods=["dance","dinner","late"], e=4,
  blurb="The Isleys' 1975 masterpiece and their only album to top the Billboard 200. It's split like a perfect evening: side one is hard, socially charged funk; side two turns down the lights for slow-burning ballads.",
  career=[(1959,"Shout!"),(1969,"It's Our Thing"),(1973,"3 + 3"),(1974,"Live It Up"),(1975,"The Heat Is On"),(1976,"Harvest for the World"),(1983,"Between the Sheets")],
  A=["Fight the Power (Parts 1 & 2) — Ernie Isley's fuzzed-out guitar against a relentless clavinet groove","The Heat Is On — the title cut keeps the temperature up","Hope You Feel Better Love — a funk-rock workout that shows off the band's rock side"],
  B=["For the Love of You — Ronald Isley's falsetto over warm keyboard pads; the definitive quiet-storm slow jam","Sensuality — Chris Jasper's synths set the mood","Make Me Say It Again Girl — an unhurried closer"],
  facts=["Their only #1 album on the Billboard 200.","\"Fight the Power\" went to #1 on the R&B chart and the Top 5 pop.","This is the '3 + 3' lineup: the three elder Isleys plus Ernie, Marvin and brother-in-law Chris Jasper."])

N("the-isley-brothers-live-it-up", label="T-Neck", moods=["dance","road"], e=4,
  blurb="The second album of the Isleys' '3 + 3' era, released the year before The Heat Is On. The younger members' rock-funk instincts are fully in charge here.",
  career=[(1969,"It's Our Thing"),(1973,"3 + 3"),(1974,"Live It Up"),(1975,"The Heat Is On"),(1976,"Harvest for the World")],
  keys=["Live It Up (Parts 1 & 2) — the funk title track","Hello It's Me — a lush, slowed-down cover of the Todd Rundgren song","Midnight Sky — Ernie Isley's guitar out front"],
  facts=["Pull it next to The Heat Is On (same section, right beside it) to hear the band's 1974–75 run back to back."])

N("silk-sonic-bruno-mars-anderson-an-evening-with-silk-sonic", label="Aftermath", moods=["dinner","dance","late"], e=3,
  blurb="Bruno Mars and Anderson .Paak's love letter to '70s Philly soul and slick funk: nine songs, about half an hour, with Bootsy Collins as the evening's master of ceremonies.",
  career=[(2010,"Bruno Mars – Doo-Wops & Hooligans"),(2016,"Anderson .Paak – Malibu"),(2016,"Bruno Mars – 24K Magic"),(2018,"Anderson .Paak – Oxnard"),(2021,"An Evening with Silk Sonic")],
  keys=["Silk Sonic Intro — Bootsy Collins welcomes you to the show","Leave the Door Open — the stacked harmonies and string swells are pure Delfonics/Stylistics","Fly as Me — the most funk-heavy cut; listen to .Paak's drumming and ad-libs","Smokin Out the Window — a comic, soapy breakup ballad","Skate — roller-rink disco with a Latin-percussion lift"],
  facts=["\"Leave the Door Open\" won four Grammys, including Record and Song of the Year.","The duo came together while .Paak was opening for Bruno Mars on the 24K Magic World Tour.","Bootsy Collins is credited as the album's 'special guest host'."])

N("spinners-pick-of-the-litter", label="Atlantic", moods=["dinner","sunday"], e=3,
  blurb="A 1975 Spinners set from their golden run with producer Thom Bell in Philadelphia, with Philippé Wynne's ad-libs and Bell's sweeping arrangements.",
  career=[(1973,"Spinners"),(1974,"Mighty Love"),(1975,"Pick of the Litter"),(1976,"Happiness Is Being with the Spinners")],
  keys=["They Just Can't Stop It the (Games People Play) — the hit; listen for the Philly strings and vibes"],
  facts=["Produced by Thom Bell, the architect of the Philly soul sound.","\"Games People Play\" was a Top 5 pop hit in 1975."])

N("aretha-franklin-this-girl-s-in-love-with-you", label="Atlantic", moods=["sunday","deep"], e=3,
  blurb="Aretha at the height of her Atlantic years, reshaping other people's songs into her own: the Beatles, the Band, Bacharach and Southern soul.",
  career=[(1967,"I Never Loved a Man the Way I Love You"),(1968,"Lady Soul"),(1970,"This Girl's in Love with You"),(1971,"Live at Fillmore West"),(1972,"Amazing Grace")],
  keys=["Call Me — her own song, a gorgeous ballad","Eleanor Rigby — the Beatles turned into gospel-soul","The Weight — the Band's song with Duane Allman on slide guitar","Let It Be — her version came out before the Beatles' own","Share Your Love with Me"],
  facts=["Duane Allman plays slide on \"The Weight\".","Aretha's \"Let It Be\" was released a couple of months before the Beatles' single."])

N("52nd-street-tell-me-how-it-feels", label="", moods=["dance","late"], e=4,
  blurb="A 1985 12\" from 52nd Street, a Manchester soul/electro-funk group who started out on Factory Records. Three mixes: extended, single and dub.",
  listen="Start with the extended mix, then flip to the dub to hear the drum machine and bass on their own.", facts=[])

N("lionel-richie-can-t-slow-down", label="Motown", moods=["dance","dinner","road"], e=3,
  blurb="Lionel Richie's second solo album was a monster: a Grammy Album of the Year that took him from Commodores frontman to one of the biggest pop stars of the '80s.",
  career=[(1977,"Commodores – Commodores"),(1982,"Lionel Richie"),(1983,"Can't Slow Down"),(1986,"Dancing on the Ceiling")],
  A=["Can't Slow Down","All Night Long (All Night) — the Caribbean-flavored #1; try the chant at the end","Penny Lover","Stuck on You — Richie's country side"],
  B=["Running with the Night — a great '80s pop-rock guitar solo","Love Will Find a Way","The Only One","Hello — the #1 ballad (and the famous clay-bust music video)"],
  facts=["Won the Grammy for Album of the Year.","\"All Night Long\" and \"Hello\" both hit #1 on the Hot 100."])

N("creative-source-migration", label="Sussex", moods=["sunday","late"], e=3,
  blurb="The second album by Creative Source, a Los Angeles vocal group, on Sussex Records (Bill Withers' label at the time). It's a smooth, psychedelic-tinged soul record that has picked up a cult following among collectors.",
  facts=["Sussex Records was also home to Bill Withers and Sixto Rodriguez."])

N("l-t-d-something-to-love", label="A&M", moods=["dance","dinner"], e=4,
  blurb="L.T.D. (Love, Togetherness & Devotion) were a big funk band fronted by a young Jeffrey Osborne. This 1977 album gave them their breakthrough.",
  career=[(1976,"Love to the World"),(1977,"Something to Love"),(1978,"Togetherness"),(1979,"Devotion")],
  keys=["(Every Time I Turn Around) Back in Love Again — the #1 R&B smash; listen for the horn stabs"],
  facts=["Lead singer Jeffrey Osborne went on to a solo career (\"On the Wings of Love\")."])

N("ohio-players-fire", label="Mercury", moods=["dance","road"], e=5,
  blurb="The Ohio Players at their commercial peak: Fire topped both the album chart and the singles chart, and the title track opens with a fire-engine siren.",
  career=[(1972,"Pleasure"),(1974,"Skin Tight"),(1974,"Fire"),(1975,"Honey"),(1976,"Contradiction")],
  keys=["Fire — siren, whistles and that bassline; a #1 pop and R&B hit","I Want to Be Free","Together","Runnin' from the Devil"],
  facts=["Both the album and the single \"Fire\" reached #1 in the US.","The band was famous for provocative album covers; this one has a fire hose."])

N("michael-henderson-in-the-night-time", label="Buddah", moods=["late","dinner"], e=3,
  blurb="Bassist and singer Michael Henderson played electric bass in Miles Davis's band in the early '70s before moving into velvet-voiced R&B. This 1978 album is a quiet-storm favorite.",
  career=[(1976,"Solid"),(1977,"Goin' Places"),(1978,"In the Night-Time"),(1980,"Wide Receiver")],
  keys=["Take Me I'm Yours","In the Night-Time — the title track"],
  facts=["He played bass on Miles Davis albums like Jack Johnson and On the Corner.","He also sang on Norman Connors' \"You Are My Starship\"."])

N("roberta-flack-donny-hathaway-roberta-flack-donny-hathaway", label="Atlantic", moods=["sunday","dinner","late"], e=2,
  blurb="Two of soul's most elegant voices on one 1972 record. Their duets are tender and unhurried, and the record became a template for the modern R&B duet.",
  career=[(1969,"Roberta Flack – First Take"),(1970,"Donny Hathaway – Everything Is Everything"),(1972,"Roberta Flack & Donny Hathaway"),(1973,"Roberta Flack – Killing Me Softly")],
  keys=["Where Is the Love — the Grammy-winning duet","You've Got a Friend — Carole King's song as a duet","Be Real Black for Me","You've Lost That Lovin' Feelin'"],
  facts=["\"Where Is the Love\" won the Grammy for Best Pop Vocal Performance by a Duo or Group."])

N("rose-royce-rose-royce-ii-in-full-bloom", label="Whitfield", moods=["dinner","late","dance"], e=3,
  blurb="Rose Royce's second album, produced by Motown legend Norman Whitfield on his own label, came right after their Car Wash soundtrack breakthrough.",
  career=[(1976,"Car Wash (soundtrack)"),(1977,"Rose Royce II: In Full Bloom"),(1978,"Rose Royce III: Strikes Again!")],
  keys=["Wishing on a Star — Gwen Dickey's aching lead vocal","Ooh Boy","Do Your Dance"],
  facts=["Producer Norman Whitfield also co-wrote and produced Temptations classics like \"Papa Was a Rollin' Stone\"."])

N("the-chi-lites-for-god-s-sake-give-more-power-to-the-pe", label="Brunswick", moods=["sunday","deep"], e=2,
  blurb="Chicago's Chi-Lites at their peak: Eugene Record's falsetto ballads alongside socially conscious soul.",
  keys=["Have You Seen Her — the spoken-word heartbreak classic","(For God's Sake) Give More Power to the People — the protest-soul title track"],
  facts=["MC Hammer covered \"Have You Seen Her\" in 1990.","Lead singer Eugene Record wrote and produced most of the group's hits."])

N("war-galaxy", label="MCA", moods=["dance","road"], e=4,
  blurb="War's 1977 album leans into the disco and space-age era while keeping the band's Latin-funk jams.",
  career=[(1971,"All Day Music"),(1972,"The World Is a Ghetto"),(1975,"Why Can't We Be Friends?"),(1977,"Galaxy")],
  keys=["Galaxy — the title-track single"],
  facts=["War started out backing ex-Animals singer Eric Burdon (\"Spill the Wine\")."])

N("al-green-al-green-s-greatest-hits", label="Hi", moods=["sunday","dinner","late"], e=2,
  blurb="Al Green's Hi Records hits, cut in Memphis with producer Willie Mitchell. It's one of the most loved greatest-hits LPs ever made.",
  keys=["Let's Stay Together","Tired of Being Alone","I'm Still in Love with You","Love and Happiness"],
  facts=["Listen for Al Jackson Jr.'s laid-back drums and the Hi Rhythm Section; that sound is the 'Hi' signature.","It's routinely ranked among the greatest albums ever, even though it's a compilation."])

N("love-unlimited-orchestra-white-gold", label="20th Century", moods=["late","dinner"], e=3,
  blurb="Barry White's 40-plus-piece studio orchestra: lush strings, wah-wah guitar and the silky, cinematic disco-soul that defined his '70s sound.",
  facts=["The orchestra's earlier \"Love's Theme\" was a #1 instrumental in 1974."])

N("billy-ocean-night-feel-like-getting-down-stay-the-ni", label="Epic", moods=["dance","late"], e=4,
  blurb="An early-'80s Billy Ocean single, from before his mid-'80s pop run (\"Caribbean Queen\"). One song per side.", facts=[])

N("ace-spectrum-inner-spectrum", label="Atlantic", moods=["dinner","sunday"], e=3,
  blurb="The 1974 debut of Ace Spectrum, a New York soul vocal group. It's a smooth, harmony-rich Atlantic release that soul collectors prize.",
  keys=["Don't Send Nobody Else — the R&B chart single"], facts=[])

N("the-miracles-city-of-angels", label="Tamla", moods=["dance","deep"], e=4,
  blurb="After Smokey Robinson left, the Miracles reinvented themselves with Billy Griffin on lead. City of Angels is a concept album about Los Angeles and gave them their biggest hit.",
  keys=["Love Machine (Part 1) — the #1 disco-funk hit"],
  facts=["\"Love Machine\" went to #1 on the Hot 100 in 1976, the Miracles' first #1 pop hit without Smokey."])

N("the-dramatics-whatcha-see-is-whatcha-get", label="Volt", moods=["dinner","sunday"], e=3,
  blurb="A Detroit vocal group recording for Memphis's Stax/Volt. Their debut album is full of sweet harmonies and gritty grooves.",
  keys=["Whatcha See Is Whatcha Get — the hit title track","In the Rain — a thunderstorm-soaked ballad with real rain and thunder effects"], facts=["The title track was a Top 10 pop hit in 1971."])

N("pleasure-joyous", label="Fantasy", moods=["dance","sunday"], e=4,
  blurb="Pleasure were a jazz-funk band from Portland, Oregon. Their early records were produced by Wayne Henderson of the Crusaders, and the musicianship shows.",
  career=[(1975,"Dust Yourself Off"),(1976,"Accept No Substitutes"),(1977,"Joyous"),(1979,"Future Now")],
  keys=["Joyous — the title track"],
  facts=["Their later \"Glide\" (1979) is the song most people know."])

N("the-floaters-floaters", label="ABC", moods=["late","dinner"], e=2,
  blurb="The Detroit group's debut is remembered for one huge slow jam where each singer introduces himself by star sign.",
  keys=["Float On — 'Aquarius… and my name is Ralph…'. The full version runs over 11 minutes."],
  facts=["\"Float On\" reached #2 in the US and #1 in the UK in 1977."])

N("jermaine-jackson-let-s-get-serious", label="Motown", moods=["dance","road"], e=4,
  blurb="Jermaine Jackson's biggest solo album, with a title track written and produced by Stevie Wonder.",
  keys=["Let's Get Serious — Stevie Wonder co-wrote, produced and sings on it"],
  facts=["Jermaine stayed at Motown when his brothers left to become the Jacksons."])

N("melba-moore-you-stepped-into-my-life-there-s-no-othe", label="Epic", moods=["dance"], e=4,
  blurb="A 1978 disco 12\" from Broadway star Melba Moore, with one extended song per side.",
  A=["You Stepped into My Life — a disco cover of a Bee Gees song from Children of the World"],
  B=["There's No Other Like You"], facts=["Melba Moore won a Tony Award for the musical Purlie."])

N("pockets-come-go-with-us", label="Columbia", moods=["dance","dinner"], e=4,
  blurb="A Baltimore funk band brought to Columbia by Earth, Wind & Fire. Their debut was produced by EWF bassist Verdine White, and the horns show it.",
  facts=["Produced by Verdine White of Earth, Wind & Fire."])

N("ashford-simpson-solid", label="Capitol", moods=["dance","road","dinner"], e=3,
  blurb="Nick Ashford and Valerie Simpson were the married songwriters behind Motown classics like \"Ain't No Mountain High Enough\". Solid gave them their biggest hit as performers.",
  keys=["Solid — the #12 pop hit; a sing-along about love built to last"],
  facts=["They also wrote \"I'm Every Woman\" for Chaka Khan."])

N("luther-vandross-give-me-the-reason", label="Epic", moods=["dinner","late"], e=3,
  blurb="Luther Vandross in his imperial phase: immaculate vocals, rich arrangements and silky mid-'80s production.",
  keys=["Give Me the Reason — also used in the film Ruthless People","Stop to Love","There's Nothing Better Than Love — a duet with Gregory Hines"],
  facts=["Before going solo, Luther was a top session singer on records by David Bowie, Chic and Bette Midler."])

N("amii-stewart-knock-on-wood", label="Ariola", moods=["dance"], e=5,
  blurb="American singer Amii Stewart cut this disco album in London. Her makeover of Eddie Floyd's 1966 soul song became a #1 hit.",
  keys=["Knock on Wood — the #1 disco cover","Light My Fire / 137 Disco Heaven — the Doors as a disco medley"],
  facts=["\"Knock on Wood\" topped the Hot 100 in April 1979."])

N("the-ritchie-family-arabian-nights", label="Marlin", moods=["dance"], e=5,
  blurb="Disco from the production team of Jacques Morali and Henri Belolo, who went on to create Village People.",
  keys=["The Best Disco in Town — a non-stop medley of mid-'70s disco hits"],
  facts=["Morali and Belolo formed Village People the following year."])

N("sister-sledge-we-are-family", label="Cotillion", moods=["dance","road"], e=5,
  blurb="Written and produced by Nile Rodgers and Bernard Edwards of Chic, this is one of the high points of disco: tight, joyful, and all about the guitar and bass.",
  keys=["He's the Greatest Dancer","Lost in Music","We Are Family","Thinking of You"],
  facts=["\"We Are Family\" became the anthem of the 1979 World Series champion Pittsburgh Pirates.","Listen for Nile Rodgers' 'chucking' rhythm guitar; it's the Chic signature."])

N("peter-brown-a-fantasy-love-affair", label="Drive", moods=["dance","late"], e=4,
  blurb="Chicago-area musician Peter Brown made this bedroom-disco debut largely himself, and it crossed over into a hit.",
  keys=["Do Ya Wanna Get Funky with Me — the long, hypnotic dance hit","Dance with Me — a duet with Betty Wright"],
  facts=["\"Do Ya Wanna Get Funky with Me\" is often cited as the first 12\" single to sell a million copies."])

N("white-knight-shake-your-butt-yo-baby-yo", label="", moods=["dance"], e=5,
  blurb="An early-'90s dance 12\" with two versions each of \"Shake Your Butt\" and \"Yo Baby Yo\". It's an obscure release, so the details aren't verified.", facts=[])

N("sammy-virji-same-day-cleaning", label="", moods=["dance","late"], e=5,
  blurb="UK garage and bass producer Sammy Virji, one of the big names in the 2020s UK garage revival.", facts=[])

N("tina-turner-private-dancer", label="Capitol", moods=["road","dance"], e=4,
  blurb="One of pop's great comebacks. In her mid-forties and years after leaving Ike, Tina Turner made a multi-platinum album that won her several Grammys.",
  career=[(1966,"Ike & Tina – River Deep – Mountain High"),(1984,"Private Dancer"),(1986,"Break Every Rule"),(1989,"Foreign Affair")],
  A=["I Might Have Been Queen","What's Love Got to Do with It — her first (and only) #1 solo single","Show Some Respect","I Can't Stand the Rain — the Ann Peebles classic"],
  B=["Private Dancer — written by Mark Knopfler, with Jeff Beck on guitar","Let's Stay Together — the Al Green cover that launched the comeback","Better Be Good to Me","Steel Claw","Help!","1984"],
  facts=["\"What's Love Got to Do with It\" won the Grammy for Record of the Year.","Dire Straits' Mark Knopfler wrote the title track."])

N("pointer-sisters-break-out", label="Planet", moods=["dance","road"], e=5,
  blurb="The Pointer Sisters' synth-pop breakthrough. It stayed on the charts for nearly two years and kept producing hits.",
  keys=["Jump (For My Love)","Automatic — listen for Ruth Pointer's deep lead","I'm So Excited","Neutron Dance — from Beverly Hills Cop"],
  facts=["\"Jump\" and \"Automatic\" both won Grammys."])
