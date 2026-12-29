# Post per la sezione "Numeri di casa" di vicinalia.com

`post.json` contiene tutti i post LinkedIn della pagina Vicinalia usciti dal 14/10/2026, più quello in coda per il giorno dopo. Il sito lo legge ogni ora e pubblica i post nuovi all'ora di uscita (`data`, ora di Roma).

Campi di ogni post: `slug`, `data` (AAAA-MM-GG HH:MM, Europe/Rome), `rubrica`, `titolo` (titolo in pagina, frase completa, massimo 60 caratteri, fino a 90 se c'è `titolo_google`), `titolo_google` (facoltativo, massimo 60 caratteri, con le parole che si cercano, senza "| Vicinalia"), `descrizione` (meta description, da 70 a 155 caratteri, frase completa), `testo` (testo pubblicato, senza hashtag, senza la riga del link e senza le fonti), `fonti` (elenco), `immagine` (percorso in questo repository, JPEG 1200x1500), `alt`, `collegamenti` (`comuni`: codici ISTAT; `glossario` e `guide`: slug delle pagine del sito; possono essere vuoti, il sito li completa).

**Versione inglese.** Il blocco `en`, facoltativo, porta il post anche su `vicinalia.com/en/homes-in-numbers`. C'è solo per i post usciti su Instagram, riscritti per chi compra in Italia dall'estero; senza `en` il post resta solo in italiano. Campi: `slug` (in inglese, diverso da tutti gli altri), `data` (facoltativa: se manca vale quella del post), `titolo`, `titolo_google`, `descrizione` (stesse misure), `testo` (la didascalia di Instagram senza "Link in bio", hashtag e fonti), `fonti`, `immagine` (JPEG 1200x1500 in `sito/`, con `-en` in fondo al nome), `alt`. Rubrica, comuni e pagine collegate sono quelli del post italiano. I collegamenti nel testo, se servono, sono in Markdown verso le pagine `/en/...`. Un `en` aggiunto dopo a un post già sul sito entra al giro successivo.

La cartella `sito/` non si cancella: le immagini servono al sito.

Senza `titolo` e `descrizione` il post non esce sul sito. Niente puntini finali, niente trattini lunghi, niente doppioni tra i post. Il sito non rilegge i post già importati: una correzione a un post già pubblicato va fatta anche sul sito.

Prima di ogni push: `python3 sito/controlla.py`. Conta i caratteri di titolo, `titolo_google` e descrizione con le stesse misure del sito e dice quale post resterebbe fermo. Se esce con un errore si corregge il post e si rilancia: il push si fa solo quando risponde "Titoli e descrizioni a posto."
