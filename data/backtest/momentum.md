# Price momentum from the previous match: season by season

Favourites (Bet365 early chance 50%+). Signal: how far the price moved towards the team before its previous league match, minus the same for the opponent. Built by momentum.py --check.

| Season | Favourites | Best third: won minus priced | Worst third | Gap (points) | z | Best third: later price move | Worst third |
|---|---|---|---|---|---|---|---|
| 1920 | 2482 | -1.7 | -1.5 | -0.2 | -0.1 | +0.70 | -0.48 |
| 2021 | 2612 | +2.8 | -4.0 | +6.7 | +3.0 | +0.22 | -0.63 |
| 2122 | 2792 | +5.1 | -2.3 | +7.4 | +3.4 | +0.71 | -0.35 |
| 2223 | 2711 | +3.7 | -1.4 | +5.1 | +2.3 | +0.52 | -0.65 |
| 2324 | 2923 | +3.1 | +1.0 | +2.0 | +0.9 | +0.37 | -0.58 |
| 2425 | 3008 | +0.6 | -2.1 | +2.6 | +1.2 | +0.35 | -0.54 |
| 2526 | 2825 | +2.0 | -1.1 | +3.1 | +1.4 | +0.47 | -0.53 |
| 2627 | 1118 | -2.1 | -1.1 | -1.0 | -0.3 | +0.87 | -0.52 |
| all | 20471 | +1.9 | -1.5 | +3.4 | +4.2 | +0.49 | -0.52 |

Team names in the newest season's files (for the name matcher):

- soccer_epl: Arsenal, Aston Villa, Bournemouth, Brentford, Brighton, Chelsea, Coventry, Crystal Palace, Everton, Fulham, Hull, Ipswich, Leeds, Liverpool, Man City, Man United, Newcastle, Nott'm Forest, Sunderland, Tottenham
- soccer_efl_champ: Birmingham, Blackburn, Bolton, Bristol City, Burnley, Cardiff, Charlton, Derby, Lincoln, Middlesbrough, Millwall, Norwich, Portsmouth, Preston, QPR, Sheffield United, Southampton, Stoke, Swansea, Watford, West Brom, West Ham, Wolves, Wrexham
- soccer_england_league1: AFC Wimbledon, Barnsley, Blackpool, Bradford, Bromley, Burton, Cambridge, Doncaster, Huddersfield, Leicester, Leyton Orient, Luton, Mansfield, Milton Keynes Dons, Notts County, Oxford, Peterboro, Plymouth, Reading, Sheffield Weds, Stevenage, Stockport, Wigan, Wycombe
- soccer_england_league2: Accrington, Barnet, Bristol Rvs, Cheltenham, Chesterfield, Colchester, Crawley Town, Crewe, Exeter, Fleetwood Town, Gillingham, Grimsby, Newport County, Northampton, Oldham, Port Vale, Rochdale, Rotherham, Salford, Shrewsbury, Swindon, Tranmere, Walsall, York
- soccer_spl: Aberdeen, Celtic, Dundee, Dundee United, Falkirk, Hearts, Hibernian, Kilmarnock, Motherwell, Rangers, St Johnstone, St Mirren
- soccer_germany_bundesliga: Augsburg, Bayern Munich, Dortmund, Ein Frankfurt, Elversberg, FC Koln, Freiburg, Hamburg, Hoffenheim, Leverkusen, M'gladbach, Mainz, Paderborn, RB Leipzig, Schalke 04, Stuttgart, Union Berlin, Werder Bremen
- soccer_germany_bundesliga2: Bielefeld, Bochum, Braunschweig, Cottbus, Darmstadt, Dresden, Greuther Furth, Hannover, Heidenheim, Hertha, Holstein Kiel, Kaiserslautern, Karlsruhe, Magdeburg, Nurnberg, Osnabruck, St Pauli, Wolfsburg
- soccer_spain_la_liga: Alaves, Ath Bilbao, Ath Madrid, Barcelona, Betis, Celta, Elche, Espanol, Getafe, La Coruna, Levante, Malaga, Osasuna, Real Madrid, Santander, Sevilla, Sociedad, Valencia, Vallecano, Villarreal
- soccer_spain_segunda_division: Albacete, Almeria, Andorra, Burgos, Cadiz, Castellon, Celta B, Ceuta, Cordoba, Eibar, Eldense, Girona, Granada, Las Palmas, Leganes, Mallorca, Oviedo, Sabadell, Sociedad B, Sp Gijon, Tenerife, Valladolid
- soccer_italy_serie_a: Atalanta, Bologna, Cagliari, Como, Fiorentina, Frosinone, Genoa, Inter, Juventus, Lazio, Lecce, Milan, Monza, Napoli, Parma, Roma, Sassuolo, Torino, Udinese, Venezia
- soccer_italy_serie_b: Arezzo, Ascoli, Avellino, Benevento, Carrarese, Catanzaro, Cesena, Cremonese, Empoli, Juve Stabia, Mantova, Modena, Padova, Palermo, Pisa, Sampdoria, Sudtirol, Verona, Vicenza, Virtus Entella
- soccer_france_ligue_one: Angers, Auxerre, Brest, Le Havre, Le Mans, Lens, Lille, Lorient, Lyon, Marseille, Monaco, Nice, Paris FC, Paris SG, Rennes, Strasbourg, Toulouse, Troyes
- soccer_france_ligue_two: Annecy, Boulogne, Clermont, Dijon, Dunkerque, Grenoble, Guingamp, Laval, Metz, Montpellier, Nancy, Nantes, Pau FC, Red Star, Reims, Rodez, Sochaux, St Etienne
- soccer_netherlands_eredivisie: AZ Alkmaar, Ajax, Cambuur, Den Haag, Excelsior, Feyenoord, For Sittard, Go Ahead Eagles, Groningen, Heerenveen, Nijmegen, PSV Eindhoven, Sparta Rotterdam, Telstar, Twente, Utrecht, Willem II, Zwolle
- soccer_belgium_first_div: Anderlecht, Antwerp, Beveren, Cercle Brugge, Charleroi, Club Brugge, Genk, Gent, Kortrijk, Lommel SK, Mechelen, Oud-Heverlee Leuven, RAAL La Louviere, St Truiden, St. Gilloise, Standard, Waregem, Westerlo
- soccer_portugal_primeira_liga: Academico Viseu, Alverca, Arouca, Benfica, Casa Pia, Estoril, Estrela, Famalicao, Gil Vicente, Guimaraes, Maritimo, Moreirense, Nacional, Porto, Rio Ave, Santa Clara, Sp Braga, Sp Lisbon
- soccer_turkey_super_league: Alanyaspor, Amedspor, Besiktas, Buyuksehyr, Corum, Erzurumspor, Eyupspor, Fenerbahce, Galatasaray, Gaziantep, Genclerbirligi, Goztep, Kasimpasa, Kocaelispor, Konyaspor, Rizespor, Samsunspor, Trabzonspor
- soccer_greece_super_league: AEK, Aris, Asteras Tripolis, Atromitos, Iraklis, Kalamata, Kifisia, Levadeiakos, OFI Crete, Olympiakos, PAOK, Panathinaikos, Panetolikos, Volos NFC
