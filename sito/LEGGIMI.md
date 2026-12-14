# Post per la sezione "Numeri di casa" di vicinalia.com

`post.json` contiene tutti i post LinkedIn della pagina Vicinalia usciti dal 14/10/2026, più quello in coda per il giorno dopo. Il sito lo legge ogni ora e pubblica i post nuovi all'ora di uscita (`data`, ora di Roma).

Campi di ogni post: `slug`, `data` (AAAA-MM-GG HH:MM, Europe/Rome), `rubrica`, `titolo` (titolo della pagina, al massimo 60 caratteri circa, frase completa), `descrizione` (meta description, al massimo 155 caratteri, frase completa), `testo` (testo pubblicato, senza hashtag, senza la riga del link e senza le fonti), `fonti` (elenco), `immagine` (percorso in questo repository, JPEG 1200x1500), `alt`, `collegamenti` (`comuni`: codici ISTAT; `glossario` e `guide`: slug delle pagine del sito; possono essere vuoti, il sito li completa).

La cartella `sito/` non si cancella: le immagini servono al sito.

Se `titolo` o `descrizione` mancano, il sito li ricava dal testo e possono uscire troncati. Il sito non rilegge i post già importati: una correzione a un post già pubblicato va fatta anche sul sito.
