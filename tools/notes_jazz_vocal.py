NOTES = {}
def N(i, **k): NOTES[i] = k
# ---------- BLUE: JAZZ ----------
N("george-benson-in-flight", label="Warner Bros.", moods=["sunday","dinner"], e=3,
  blurb="The follow-up to Breezin' (the first jazz album to go platinum). Benson and producer Tommy LiPuma lean further into his singing while keeping long, fluid guitar solos.",
  career=[(1964,"The New Boss Guitar"),(1976,"Breezin'"),(1977,"In Flight"),(1978,"Weekend in L.A."),(1980,"Give Me the Night")],
  keys=["Nature Boy — listen for him scat-singing in unison with his own guitar lines","The World Is a Ghetto — a long, simmering take on War's song","Everything Must Change","Valdez in the Country — a Donny Hathaway instrumental"],
  facts=["Benson's trademark is singing in unison with his guitar solos.","Breezin', the album before this one, was the first jazz album certified platinum."])

N("charles-lloyd-forest-flower-charles-lloyd-at-monterey", label="Atlantic", moods=["deep","sunday"], e=3,
  blurb="Recorded live at the 1966 Monterey Jazz Festival by a young quartet: Charles Lloyd, a 21-year-old Keith Jarrett, Cecil McBee and Jack DeJohnette. It became a crossover hit with the rock audience.",
  career=[(1964,"Discovery!"),(1966,"Dream Weaver"),(1967,"Forest Flower"),(1967,"Love-In")],
  keys=["Forest Flower – Sunrise / Sunset — the two-part title piece, from lyrical to searching","East of the Sun — a standard, played gently"],
  facts=["Pianist Keith Jarrett and drummer Jack DeJohnette went on to become jazz giants.","Lloyd's quartet went on to play the Fillmore alongside rock bands, which was rare for a jazz group at the time."])

N("lonnie-liston-smith-the-cosmic-reflections-of-a-golden-dream", label="Flying Dutchman", moods=["late","sunday","deep"], e=2,
  blurb="Keyboardist Lonnie Liston Smith, a veteran of Pharoah Sanders' and Miles Davis's bands, made dreamy, spiritual jazz-funk. Shimmering Fender Rhodes and soft grooves are the whole point.",
  career=[(1973,"Astral Traveling"),(1975,"Expansions"),(1976,"Reflections of a Golden Dream"),(1976,"Renaissance")],
  listen="Let it play through. Listen for the Rhodes layered over percussion and the soft, chanted vocals. This is ambient soul before the term existed.",
  facts=["He played keyboards on Miles Davis's On the Corner and Big Fun sessions."])

N("herb-alpert-rise-aranjuez-mon-amour", label="A&M", moods=["late","dinner"], e=3,
  blurb="The 1979 smash that made Herb Alpert the only artist to top the Hot 100 both as a singer and as an instrumentalist. One song per side.",
  A=["Rise — slowed-down disco-jazz trumpet; co-written by his nephew Randy 'Badazz' Alpert"],
  B=["Aranjuez (Mon Amour) — based on Rodrigo's Concierto de Aranjuez"],
  facts=["His other #1 was the vocal \"This Guy's in Love with You\" (1968).","The Notorious B.I.G.'s \"Hypnotize\" samples \"Rise\".","Alpert is the 'A' in A&M Records."])

N("billie-holiday-billie-holiday-s-greatest-hits", label="MCA / Decca", moods=["late","deep"], e=2,
  blurb="A collection from Billie Holiday's Decca years (1944–1950), when she often recorded with strings and lush backing.",
  listen="Listen to her phrasing. She sings behind the beat, bending melodies like a horn player.",
  facts=["Her first Decca hit was \"Lover Man\" (1944)."])

N("mel-lewis-and-the-jazz-orchest-make-me-smile-other-new-works-by-bob-bro", label="Finesse / Columbia", moods=["deep","late"], e=3,
  blurb="A big band recorded live at New York's Village Vanguard, playing adventurous new compositions and arrangements by valve trombonist Bob Brookmeyer.",
  listen="Treat it like a short story collection. Brookmeyer's charts shift moods, textures and tempos inside each piece.",
  facts=["This band has played Monday nights at the Village Vanguard since 1966, first as the Thad Jones/Mel Lewis Orchestra and today as the Vanguard Jazz Orchestra."])

N("the-blackbyrds-city-life", label="Fantasy", moods=["sunday","dance","road"], e=4,
  blurb="Trumpeter Donald Byrd formed the Blackbyrds from his students at Howard University. City Life is their jazz-funk high point.",
  career=[(1974,"The Blackbyrds"),(1974,"Flying Start"),(1975,"City Life"),(1976,"Unfinished Business")],
  keys=["Rock Creek Park — named for the D.C. park and one of the most sampled grooves in hip-hop","Happy Music — the hit single"],
  facts=["Donald Byrd himself was a hard-bop trumpet star on Blue Note before turning to jazz-funk."])

N("gary-bartz-music-is-my-sanctuary", label="Capitol", moods=["sunday","late"], e=3,
  blurb="Saxophonist Gary Bartz (who played with Miles Davis around 1970) made a turn to warm, spiritual jazz-funk, produced by Larry Mizell of Sky High Productions.",
  keys=["Music Is My Sanctuary — the title track; mellow, uplifting, much loved by DJs"],
  facts=["Larry Mizell also produced Donald Byrd's Places and Spaces."])

N("roy-ayers-ubiquity-a-tear-to-a-smile", label="Polydor", moods=["sunday","late"], e=3,
  blurb="Vibraphonist Roy Ayers and his band Ubiquity, mid-'70s. The record mixes jazz-funk grooves with soulful vocals.",
  listen="Listen for Ayers' vibraphone floating above the rhythm section. It's the sound that later fed neo-soul and hip-hop.", facts=[])

N("roy-ayers-ubiquity-everybody-loves-the-sunshine", label="Polydor", moods=["sunday","dinner","late"], e=2,
  blurb="Roy Ayers' most famous album. The hazy, summery title track has become one of the most sampled songs in hip-hop and R&B.",
  career=[(1973,"Coffy (soundtrack)"),(1975,"A Tear to a Smile"),(1976,"Everybody Loves the Sunshine"),(1977,"Lifeline")],
  keys=["Everybody Loves the Sunshine — the vibraphone shimmer and synth bass","Hello Love"],
  facts=["Mary J. Blige's \"My Life\" is built on \"Everybody Loves the Sunshine\"."])

N("grover-washington-jr-mister-magic", label="Kudu", moods=["sunday","dinner"], e=3,
  blurb="Grover Washington Jr.'s crossover breakthrough, arranged by Bob James for Creed Taylor's Kudu label.",
  career=[(1971,"Inner City Blues"),(1975,"Mister Magic"),(1975,"Feels So Good"),(1980,"Winelight")],
  A=["Earth Tones","Passion Flower — the Billy Strayhorn ballad"],B=["Mister Magic — the hit; long, loose, Ralph MacDonald's percussion","Black Frost"],
  facts=["His later Winelight (1980) includes \"Just the Two of Us\" with Bill Withers."])

N("gato-barbieri-caliente", label="A&M", moods=["late","dinner"], e=3,
  blurb="Argentine tenor saxophonist Gato Barbieri, with Herb Alpert producing, playing lush Latin-jazz with a raspy, emotional tone.",
  keys=["Europa (Earth's Cry Heaven's Smile) — the Santana song; Gato's signature"],
  facts=["Gato won a Grammy for his score to Last Tango in Paris (1972)."])

N("michael-franks-the-sleeping-gypsy", label="Warner Bros.", moods=["sunday","dinner"], e=2,
  blurb="Michael Franks' soft-spoken jazz-pop, with an all-star band: Joe Sample, Larry Carlton, David Sanborn and Michael Brecker. Part of it was recorded in Brazil.",
  keys=["The Lady Wants to Know","Antonio's Song (The Rainbow) — a tribute to Antônio Carlos Jobim"],
  facts=["It's a touchstone of 'yacht' jazz-pop. The mood is quiet, witty and warm."])

N("jimmy-scott-the-source", label="Atlantic", moods=["late","deep"], e=1,
  blurb="'Little' Jimmy Scott's high, ethereal voice (caused by the genetic condition Kallmann syndrome) is like no other. Produced by Joel Dorn for Atlantic.",
  listen="Listen to how far behind the beat he sings, stretching every line. Put it on late with the lights low.",
  facts=["Scott's career revived in the 1990s, including an appearance in the final episode of Twin Peaks.","Admirers included Madonna and Lou Reed."])

N("airto-fingers", label="CTI", moods=["dance","deep"], e=4,
  blurb="Brazilian percussionist Airto Moreira, who played with Miles Davis and Return to Forever. Fingers is a fiery Brazilian jazz-fusion record, with vocalist Flora Purim.",
  listen="Focus on the percussion: cuíca, berimbau and hand percussion layered under fusion keys.",
  facts=["Airto played percussion in Miles Davis's band around 1970."])

N("ramsey-lewis-salongo", label="Columbia", moods=["sunday","dance"], e=3,
  blurb="Chicago pianist Ramsey Lewis in his 1970s jazz-funk phase, which followed the Earth, Wind & Fire-assisted Sun Goddess (1974).",
  career=[(1965,"The In Crowd"),(1974,"Sun Goddess"),(1976,"Salongo")],
  facts=["Maurice White of Earth, Wind & Fire was once Ramsey Lewis's drummer."])

N("duke-ellington-and-his-famous--the-best-of-duke-ellington", label="Capitol", moods=["dinner","sunday"], e=3,
  blurb="A compilation of Duke Ellington's Capitol recordings from the 1950s, a transitional period just before his famous 1956 Newport comeback.",
  listen="Listen for the individual voices in the band. Ellington wrote for specific players, not generic sections.",
  facts=["Ellington's band played almost continuously for about 50 years."])

N("the-dukes-of-dixieland-breakin-it-up-on-broadway", label="Columbia", moods=["dinner","road"], e=4,
  blurb="New Orleans revivalists led by the Assunto brothers, playing Broadway show tunes Dixieland-style.", facts=[])

N("maynard-ferguson-the-best-of-maynard-ferguson", label="Columbia", moods=["road","dance"], e=5,
  blurb="Highlights from Maynard Ferguson's 1970s Columbia years: big-band jazz-pop with his famous stratospheric high-note trumpet.",
  facts=["His cover of \"Gonna Fly Now\" (Theme from Rocky) was a Top 40 hit in 1977."])

N("chuck-mangione-live-at-the-hollywood-bowl", label="A&M", moods=["sunday","road"], e=3,
  blurb="Released as An Evening of Magic: Live at the Hollywood Bowl, this double LP catches flugelhorn player Chuck Mangione at the peak of his late-'70s fame.",
  facts=["His \"Feels So Good\" was a Top 5 pop hit in 1978. It was a rare instrumental smash."])

N("herbie-mann-push-push", label="Embryo", moods=["dance","road"], e=4,
  blurb="Flautist Herbie Mann's 1971 soul-jazz party record, featuring Duane Allman on guitar. It's notorious for its shirtless cover photo.",
  keys=["Push Push — the funky title track","What's Going On — Marvin Gaye's song as a flute-led groove"],
  facts=["Duane Allman recorded this months before his death in late 1971."])

N("herbie-mann-discotheque", label="Atlantic", moods=["dance"], e=5,
  blurb="Herbie Mann leaning fully into disco in 1975. The single from this album was a club hit.",
  keys=["Hijack — the disco hit"], facts=[])

N("chuck-mangione-placeholder", facts=[])
# ---------- PURPLE: VOCAL / COUNTRY / EASY ----------
N("the-ray-charles-singers-songs-for-lonesome-lovers", label="Command", moods=["sunday","dinner"], e=1,
  blurb="Not that Ray Charles! This choir was led by Ray Charles the arranger and choral director (born Charles Raymond Offenberg), known for TV work like The Perry Como Show. Soft, close-harmony easy listening from 1964.",
  facts=["Command Records was famous for audiophile 'stereo spectacular' recordings."])

N("frank-sinatra-september-of-my-years", label="Reprise", moods=["late","deep"], e=1,
  blurb="Sinatra, approaching 50, reflects on time and aging, with achingly beautiful arrangements by Gordon Jenkins. It won the Grammy for Album of the Year.",
  career=[(1955,"In the Wee Small Hours"),(1956,"Songs for Swingin' Lovers!"),(1958,"Only the Lonely"),(1965,"September of My Years"),(1966,"Strangers in the Night")],
  keys=["It Was a Very Good Year — Grammy-winning vocal","September Song"],
  facts=["Won the Grammy for Album of the Year (1966)."])

N("frank-sinatra-frank-sinatra-in-hollywood-19431949", label="Columbia", moods=["dinner","sunday"], e=2,
  blurb="Songs from the young Sinatra's 1940s movie years at Columbia, when he was the bobby-soxers' idol.", facts=[])

N("andy-williams-andy-company", label="Columbia Special Products", moods=["sunday"], e=2,
  blurb="A budget Andy Williams LP made for Woolworth. Side two features the Williams family and the Osmond Brothers, whom Andy helped make famous on his TV show.",
  facts=["The Osmonds became stars as regulars on The Andy Williams Show."])

N("the-kendalls-just-like-real-people", label="Ovation", moods=["road","sunday"], e=3,
  blurb="Father–daughter country duo Royce and Jeannie Kendall. Their cheating songs and tight harmonies made them a late-'70s country chart fixture.",
  facts=["Their \"Heaven's Just a Sin Away\" (1977) won a Grammy."])

N("johnny-mathis-me-and-mrs-jones", label="Columbia", moods=["late","dinner"], e=2,
  blurb="Johnny Mathis takes on early-'70s soul hits, including the Billy Paul title song, in his silky style.", facts=[])

N("dean-martin-dean-martin-s-greatest-hits-vol-2", label="Reprise", moods=["dinner","sunday"], e=2,
  blurb="Dino's Reprise-era hits. Relaxed, swinging, cocktail-hour crooning.", facts=[])

N("mantovani-mantovani-plays-music-from-exodus-and-ot", label="London", moods=["sunday","dinner"], e=1,
  blurb="Mantovani's famous 'cascading strings' take on 1960 film themes, led by Exodus.", facts=["The 'cascading strings' effect gave his orchestra a sound you can spot in seconds."])

N("nat-king-cole-love-is-the-thing", label="Capitol", moods=["late","dinner","sunday"], e=1,
  blurb="Nat King Cole's first album with arranger Gordon Jenkins: lush strings, romantic standards, and a #1 album in 1957.",
  keys=["When I Fall in Love","Stardust","Ain't Misbehavin'"],
  facts=["Gordon Jenkins also arranged Sinatra's September of My Years (shelved in the Vocal section)."])

N("lawrence-welk-galveston", label="Ranwood", moods=["sunday"], e=2,
  blurb="TV bandleader Lawrence Welk's 'champagne music' covering the Glen Campbell hit and other late-'60s songs.", facts=[])

N("waylon-jennings-willie-nelson--wanted-the-outlaws", label="RCA Victor", moods=["road"], e=3,
  blurb="RCA's compilation of outlaw country: Waylon, Willie, Jessi Colter and Tompall Glaser. It became a phenomenon.",
  keys=["Good Hearted Woman — Waylon and Willie's duet","My Heroes Have Always Been Cowboys"],
  facts=["The first country album certified platinum (a million copies).","Jessi Colter was married to Waylon Jennings."])

N("franklyn-ajaye-don-t-smoke-dope-fry-your-hair", label="Little David", moods=["dinner"], e=2,
  blurb="A stand-up album from Franklyn Ajaye, 'the Jazz Comedian', known for his laid-back delivery. Little David was the label Flip Wilson co-founded.",
  facts=["Ajaye acted in the 1976 film Car Wash."])

N("david-moreno-spanish-guitars", label="Capitol", moods=["dinner","sunday"], e=2,
  blurb="A stereo Spanish-guitar LP on Capitol. It's an obscure release, so details beyond the jacket aren't verified.", facts=[])

N("g-katsaros-greece", label="National Tourist Organisation of Greece", moods=["dinner","sunday"], e=2,
  blurb="A promotional LP of Greek music arranged and conducted by G. Katsaros, issued by the National Tourist Organisation of Greece. Little documentation exists.", facts=[])
del NOTES["chuck-mangione-placeholder"]
