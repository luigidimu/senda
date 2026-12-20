// Testi dell'interfaccia. Per aggiungere una lingua: copia un blocco, traducilo, crea libri-<codice>.json.
const LINGUE = {
  it: { nome: 'Italiano', bandiera: 'IT' },
  en: { nome: 'English', bandiera: 'EN' },
  es: { nome: 'Español', bandiera: 'ES' },
  pt: { nome: 'Português', bandiera: 'PT' },
  fr: { nome: 'Français', bandiera: 'FR' },
};

const TESTI = {
  it: {
    tabFeed: 'Feed', tabRipasso: 'Ripasso', tabSalvati: 'Salvati', tabIo: 'Io',
    lingua: 'Lingua', lettura: 'Lettura',
    letturaNota: (n) => `Obiettivo: 15 minuti al giorno, 5 giorni su 7. Il giorno conta se premi il tasto o se scorri almeno ${n} schede.`,
    hoLetto: 'Ho letto 15 minuti oggi', oggiSegnato: 'Oggi fatto (tocca per togliere)', segnato: 'Segnato.',
    giorni: ['L', 'M', 'M', 'G', 'V', 'S', 'D'], giornoFatto: 'Giorno di lettura fatto',
    aggiungi: 'Aggiungi una tua scheda', phLibro: 'Libro', phTitolo: "L'idea in una riga", phTesto: 'Spiegala con parole tue (2-4 frasi)',
    phTema: 'Tema (es. soldi, abitudini, lavoro)', salvaScheda: 'Salva scheda', aggiuntaFeed: 'Scheda aggiunta al feed',
    nuovoLibro: 'Nuovo libro con Claude', nuovoLibroNota: 'Copia il prompt, incollalo in Claude con il titolo del libro, poi incolla qui la risposta.',
    copiaPrompt: 'Copia il prompt', phImport: 'Incolla qui il JSON di Claude', importa: 'Importa schede',
    promptCopiato: 'Prompt copiato', copiaDalRiquadro: 'Copia il testo dal riquadro', importate: (n) => `${n} schede importate`,
    nonLeggo: 'Non riesco a leggerlo: incolla solo il JSON',
    backup: 'Backup', backupNota: 'I dati stanno solo su questo telefono. Esporta ogni tanto.', esporta: 'Esporta', ripristina: 'Ripristina',
    backupOk: 'Backup ripristinato', fileNonValido: 'File non valido',
    tutti: 'Tutti', leMie: 'Le mie', tuaNota: 'tua nota', salva: 'Salva', salvata: 'Salvata', annulla: 'Annulla',
    salvaIn: 'Salva in…', phRaccolta: 'Nuova raccolta', raccoltaBase: 'Da ripassare',
    salvataIn: (r) => `Salvata in «${r}». Ripasso domani.`, tolta: 'Tolta dai salvati',
    fineFeed: (n) => `Hai visto tutte le ${n} schede.<br><br>Aggiungi un libro dalla scheda <b>⚙</b>.`,
    vuotoLingua: 'Ancora nessuna scheda in questa lingua.<br><br>Aggiungine dalla scheda <b>⚙</b>.',
    daRipassare: (n, r) => `${n} da ripassare · ${r}`, prova: 'Prova a ricordare la spiegazione, poi tocca la scheda',
    nonRicordavo: 'Non la ricordavo', ricordavo: 'La ricordavo',
    nienteOggi: (d) => `Niente da ripassare oggi.<br>Prossimo ripasso: <b>${d}</b>`,
    salvaQualcosa: 'Salva qualche scheda dal feed:<br>te la riproporrò dopo 1, 3, 7, 14 e 30 giorni.',
    tutte: 'Tutte', togli: 'Togli', nessunaSalvata: 'Nessuna scheda salvata qui.',
    linguaPrompt: 'italiano',
  },
  en: {
    tabFeed: 'Feed', tabRipasso: 'Review', tabSalvati: 'Saved', tabIo: 'Me',
    lingua: 'Language', lettura: 'Reading',
    letturaNota: (n) => `Goal: 15 minutes a day, 5 days out of 7. A day counts if you tap the button or scroll through at least ${n} cards.`,
    hoLetto: 'I read 15 minutes today', oggiSegnato: 'Today logged ✓ (tap to undo)', segnato: 'Logged. Well done.',
    giorni: ['M', 'T', 'W', 'T', 'F', 'S', 'S'], giornoFatto: 'Reading day done',
    aggiungi: 'Add your own card', phLibro: 'Book', phTitolo: 'The idea in one line', phTesto: 'Explain it in your own words (2-4 sentences)',
    phTema: 'Topic (e.g. money, habits, work)', salvaScheda: 'Save card', aggiuntaFeed: 'Card added to your feed',
    nuovoLibro: 'New book with Claude', nuovoLibroNota: 'Copy the prompt, paste it into Claude with the book title, then paste the reply here.',
    copiaPrompt: 'Copy the prompt', phImport: "Paste Claude's JSON here", importa: 'Import cards',
    promptCopiato: 'Prompt copied', copiaDalRiquadro: 'Copy the text from the box', importate: (n) => `${n} cards imported`,
    nonLeggo: "Can't read that: paste only the JSON",
    backup: 'Backup', backupNota: 'Your data lives only on this phone. Export now and then.', esporta: 'Export', ripristina: 'Restore',
    backupOk: 'Backup restored', fileNonValido: 'Invalid file',
    tutti: 'All', leMie: 'Mine', tuaNota: 'your note', salva: 'Save', salvata: 'Saved', annulla: 'Cancel',
    salvaIn: 'Save to…', phRaccolta: 'New collection', raccoltaBase: 'To review',
    salvataIn: (r) => `Saved to “${r}”. Review tomorrow.`, tolta: 'Removed from saved',
    fineFeed: (n) => `You've seen all ${n} cards.<br><br>Add a book from the <b>⚙</b> tab.`,
    vuotoLingua: 'No cards in this language yet.<br><br>Add some from the <b>⚙</b> tab.',
    daRipassare: (n, r) => `${n} to review · ${r}`, prova: 'Try to recall the explanation, then tap the card',
    nonRicordavo: "Didn't remember", ricordavo: 'Remembered',
    nienteOggi: (d) => `Nothing to review today.<br>Next review: <b>${d}</b>`,
    salvaQualcosa: "Save a few cards from the feed:<br>you'll see them again after 1, 3, 7, 14 and 30 days.",
    tutte: 'All', togli: 'Remove', nessunaSalvata: 'No saved cards here.',
    linguaPrompt: 'English',
  },
  es: {
    tabFeed: 'Feed', tabRipasso: 'Repaso', tabSalvati: 'Guardadas', tabIo: 'Yo',
    lingua: 'Idioma', lettura: 'Lectura',
    letturaNota: (n) => `Meta: 15 minutos al día, 5 días de 7. El día cuenta si pulsas el botón o si recorres al menos ${n} fichas.`,
    hoLetto: 'Hoy he leído 15 minutos', oggiSegnato: 'Hoy marcado ✓ (toca para quitar)', segnato: 'Marcado. ¡Bien!',
    giorni: ['L', 'M', 'X', 'J', 'V', 'S', 'D'], giornoFatto: 'Día de lectura completado',
    aggiungi: 'Añade tu propia ficha', phLibro: 'Libro', phTitolo: 'La idea en una línea', phTesto: 'Explícala con tus palabras (2-4 frases)',
    phTema: 'Tema (p. ej. dinero, hábitos, trabajo)', salvaScheda: 'Guardar ficha', aggiuntaFeed: 'Ficha añadida al feed',
    nuovoLibro: 'Nuevo libro con Claude', nuovoLibroNota: 'Copia el prompt, pégalo en Claude con el título del libro y pega aquí la respuesta.',
    copiaPrompt: 'Copiar el prompt', phImport: 'Pega aquí el JSON de Claude', importa: 'Importar fichas',
    promptCopiato: 'Prompt copiado', copiaDalRiquadro: 'Copia el texto del recuadro', importate: (n) => `${n} fichas importadas`,
    nonLeggo: 'No puedo leerlo: pega solo el JSON',
    backup: 'Copia de seguridad', backupNota: 'Tus datos están solo en este teléfono. Exporta de vez en cuando.', esporta: 'Exportar', ripristina: 'Restaurar',
    backupOk: 'Copia restaurada', fileNonValido: 'Archivo no válido',
    tutti: 'Todos', leMie: 'Mías', tuaNota: 'tu nota', salva: 'Guardar', salvata: 'Guardada', annulla: 'Cancelar',
    salvaIn: 'Guardar en…', phRaccolta: 'Nueva colección', raccoltaBase: 'Para repasar',
    salvataIn: (r) => `Guardada en «${r}». Repaso mañana.`, tolta: 'Quitada de guardadas',
    fineFeed: (n) => `Has visto las ${n} fichas.<br><br>Añade un libro desde la pestaña <b>⚙</b>.`,
    vuotoLingua: 'Todavía no hay fichas en este idioma.<br><br>Añádelas desde la pestaña <b>⚙</b>.',
    daRipassare: (n, r) => `${n} por repasar · ${r}`, prova: 'Intenta recordar la explicación y luego toca la ficha',
    nonRicordavo: 'No la recordaba', ricordavo: 'La recordaba',
    nienteOggi: (d) => `Nada que repasar hoy.<br>Próximo repaso: <b>${d}</b>`,
    salvaQualcosa: 'Guarda algunas fichas del feed:<br>te las volveré a mostrar tras 1, 3, 7, 14 y 30 días.',
    tutte: 'Todas', togli: 'Quitar', nessunaSalvata: 'No hay fichas guardadas aquí.',
    linguaPrompt: 'español',
  },
  pt: {
    tabFeed: 'Feed', tabRipasso: 'Revisão', tabSalvati: 'Salvos', tabIo: 'Eu',
    lingua: 'Idioma', lettura: 'Leitura',
    letturaNota: (n) => `Meta: 15 minutos por dia, 5 dias em 7. O dia conta se você tocar no botão ou passar por pelo menos ${n} cards.`,
    hoLetto: 'Li 15 minutos hoje', oggiSegnato: 'Hoje marcado ✓ (toque para desfazer)', segnato: 'Marcado. Mandou bem!',
    giorni: ['S', 'T', 'Q', 'Q', 'S', 'S', 'D'], giornoFatto: 'Dia de leitura concluído',
    aggiungi: 'Adicione seu próprio card', phLibro: 'Livro', phTitolo: 'A ideia em uma linha', phTesto: 'Explique com suas palavras (2-4 frases)',
    phTema: 'Tema (ex.: dinheiro, hábitos, trabalho)', salvaScheda: 'Salvar card', aggiuntaFeed: 'Card adicionado ao feed',
    nuovoLibro: 'Novo livro com o Claude', nuovoLibroNota: 'Copie o prompt, cole no Claude com o título do livro e depois cole a resposta aqui.',
    copiaPrompt: 'Copiar o prompt', phImport: 'Cole aqui o JSON do Claude', importa: 'Importar cards',
    promptCopiato: 'Prompt copiado', copiaDalRiquadro: 'Copie o texto da caixa', importate: (n) => `${n} cards importados`,
    nonLeggo: 'Não consegui ler: cole só o JSON',
    backup: 'Backup', backupNota: 'Seus dados ficam só neste celular. Exporte de vez em quando.', esporta: 'Exportar', ripristina: 'Restaurar',
    backupOk: 'Backup restaurado', fileNonValido: 'Arquivo inválido',
    tutti: 'Todos', leMie: 'Meus', tuaNota: 'sua nota', salva: 'Salvar', salvata: 'Salvo', annulla: 'Cancelar',
    salvaIn: 'Salvar em…', phRaccolta: 'Nova coleção', raccoltaBase: 'Para revisar',
    salvataIn: (r) => `Salvo em “${r}”. Revisão amanhã.`, tolta: 'Removido dos salvos',
    fineFeed: (n) => `Você viu todos os ${n} cards.<br><br>Adicione um livro na aba <b>⚙</b>.`,
    vuotoLingua: 'Ainda não há cards neste idioma.<br><br>Adicione na aba <b>⚙</b>.',
    daRipassare: (n, r) => `${n} para revisar · ${r}`, prova: 'Tente lembrar a explicação e depois toque no card',
    nonRicordavo: 'Não lembrava', ricordavo: 'Lembrava',
    nienteOggi: (d) => `Nada para revisar hoje.<br>Próxima revisão: <b>${d}</b>`,
    salvaQualcosa: 'Salve alguns cards do feed:<br>eles voltam depois de 1, 3, 7, 14 e 30 dias.',
    tutte: 'Todos', togli: 'Remover', nessunaSalvata: 'Nenhum card salvo aqui.',
    linguaPrompt: 'português do Brasil',
  },
  fr: {
    tabFeed: 'Fil', tabRipasso: 'Révision', tabSalvati: 'Enregistrées', tabIo: 'Moi',
    lingua: 'Langue', lettura: 'Lecture',
    letturaNota: (n) => `Objectif : 15 minutes par jour, 5 jours sur 7. Un jour compte si vous appuyez sur le bouton ou si vous parcourez au moins ${n} fiches.`,
    hoLetto: "J'ai lu 15 minutes aujourd'hui", oggiSegnato: "Aujourd'hui noté ✓ (touchez pour annuler)", segnato: 'Noté. Bravo !',
    giorni: ['L', 'M', 'M', 'J', 'V', 'S', 'D'], giornoFatto: 'Journée de lecture validée',
    aggiungi: 'Ajoutez votre fiche', phLibro: 'Livre', phTitolo: "L'idée en une ligne", phTesto: 'Expliquez-la avec vos mots (2-4 phrases)',
    phTema: 'Thème (ex. argent, habitudes, travail)', salvaScheda: 'Enregistrer la fiche', aggiuntaFeed: 'Fiche ajoutée au fil',
    nuovoLibro: 'Nouveau livre avec Claude', nuovoLibroNota: 'Copiez le prompt, collez-le dans Claude avec le titre du livre, puis collez la réponse ici.',
    copiaPrompt: 'Copier le prompt', phImport: 'Collez ici le JSON de Claude', importa: 'Importer les fiches',
    promptCopiato: 'Prompt copié', copiaDalRiquadro: 'Copiez le texte de la zone', importate: (n) => `${n} fiches importées`,
    nonLeggo: 'Lecture impossible : collez seulement le JSON',
    backup: 'Sauvegarde', backupNota: 'Vos données restent sur ce téléphone. Exportez de temps en temps.', esporta: 'Exporter', ripristina: 'Restaurer',
    backupOk: 'Sauvegarde restaurée', fileNonValido: 'Fichier non valide',
    tutti: 'Tous', leMie: 'Les miennes', tuaNota: 'votre note', salva: 'Enregistrer', salvata: 'Enregistrée', annulla: 'Annuler',
    salvaIn: 'Enregistrer dans…', phRaccolta: 'Nouvelle collection', raccoltaBase: 'À réviser',
    salvataIn: (r) => `Enregistrée dans « ${r} ». Révision demain.`, tolta: 'Retirée des enregistrées',
    fineFeed: (n) => `Vous avez vu les ${n} fiches.<br><br>Ajoutez un livre depuis l'onglet <b>⚙</b>.`,
    vuotoLingua: "Pas encore de fiches dans cette langue.<br><br>Ajoutez-en depuis l'onglet <b>⚙</b>.",
    daRipassare: (n, r) => `${n} à réviser · ${r}`, prova: "Essayez de vous rappeler l'explication, puis touchez la fiche",
    nonRicordavo: 'Oubliée', ricordavo: 'Je m’en souvenais',
    nienteOggi: (d) => `Rien à réviser aujourd'hui.<br>Prochaine révision : <b>${d}</b>`,
    salvaQualcosa: 'Enregistrez quelques fiches du fil :<br>elles reviendront après 1, 3, 7, 14 et 30 jours.',
    tutte: 'Toutes', togli: 'Retirer', nessunaSalvata: 'Aucune fiche enregistrée ici.',
    linguaPrompt: 'français',
  },
};

// Prompt per far generare a Claude le schede di un libro, nella lingua scelta.
function promptLibro(lingua) {
  return `Create the cards of a book for my reading app.
Book: [TITLE AND AUTHOR]

Rules:
- 8 to 14 cards depending on book length, one per key idea of the book, in the order they appear.
- Write everything in ${TESTI[lingua].linguaPrompt}.
- Each card: "titolo" (the idea in one line, max 70 characters), "storia" (3 vivid sentences with a concrete anecdote, real study, or everyday scene that opens the card), "testo" (2-3 crisp sentences stating the key idea right after the story to lock in the message), and "pratica" (1 crisp actionable sentence to apply it today). No long quotes.
- "tema": one word (habits, money, work, mind, relationships, health...).
- If you don't know the book well, say so instead of inventing.

Reply ONLY with this JSON, no other text:
{"lingua":"${lingua}","libro":"...","autore":"...","schede":[{"titolo":"...","storia":"...","testo":"...","pratica":"...","tema":"..."}]}`;
}

// ---------- testi di livelli, attività, badge ----------
const TESTI_LIVELLI = {
  it: {
    tabSentiero: 'Sentiero', liv: 'Liv.', punti: 'punti',
    tappe: ['Partenza', 'Primo passo', 'Sentiero', 'Bosco', 'Ruscello', 'Collina', 'Altopiano', 'Cresta', 'Rifugio', 'Vetta'],
    nuovoLivello: (l, n) => `Livello ${l}: ${n}`, settimanaChiusa: 'Settimana chiusa: +50 punti',
    mancano: (n, t) => `${n} punti a «${t}»`, vetta: 'Sei in vetta.',
    giorniFila: (n) => (n === 1 ? 'giorno di lettura di fila' : 'giorni di lettura di fila'), riposoUsato: 'riposo della settimana usato',
    comePunti: 'Giorno di lettura 20 punti (moltiplicato per la serie), ripasso ricordato 5, scheda tua 10, attività 10, settimana chiusa 50, scheda vista 1 (max 15 al giorno). Un giorno saltato a settimana non rompe la serie.',
    attivitaTitolo: 'Attività di oggi', attivitaNota: 'Segna quello che hai fatto. Ogni attività vale 10 punti.',
    attivitaBase: [['Allenamento', 3], ['Pasti sani', 5], ['A letto in orario', 5]],
    settimanaConta: (f, o) => `${f}/${o} questa settimana`, togliAttivita: (n) => `Togliere «${n}»?`,
    phAttivita: 'Nuova attività', volteSett: 'Volte a settimana',
    badgeTitolo: 'Traguardi', badgeNuovo: (n) => `Nuovo traguardo: ${n}`,
    badge: { primaNota: ['Prima nota', 'Scrivi una tua scheda'], libroFinito: ['Libro finito', 'Vedi tutte le schede di un libro'],
      serie7: ['7 di fila', '7 giorni di lettura di fila'], serie30: ['30 di fila', '30 giorni di lettura di fila'],
      ripassi50: ['Memoria', '50 ripassi ricordati'], note10: ['Autore', '10 schede tue'],
      settimane4: ['Costanza', '4 settimane chiuse'], attivita30: ['In forma', '30 attività fatte'], livello5: ['A metà strada', 'Raggiungi il livello 5'] },
    statistiche: 'Statistiche', puntiSettimana: 'Punti per settimana', stGiorni: 'giorni letti', stSchede: 'schede viste', stRipassi: 'ripassi ricordati', stAttivita: 'attività',
  },
  en: {
    tabSentiero: 'Path', liv: 'Lv.', punti: 'points',
    tappe: ['Trailhead', 'First step', 'Path', 'Forest', 'Stream', 'Hill', 'Plateau', 'Ridge', 'Refuge', 'Summit'],
    nuovoLivello: (l, n) => `Level ${l}: ${n}!`, settimanaChiusa: 'Week completed: +50 points',
    mancano: (n, t) => `${n} points to “${t}”`, vetta: "You're at the summit. Keep walking.",
    giorniFila: (n) => (n === 1 ? 'reading day in a row' : 'reading days in a row'), riposoUsato: "this week's rest day used",
    comePunti: 'Points: reading day 20 (× streak), review remembered 5, your card 10, activity 10, week completed 50, card viewed 1 (max 15 a day). One missed day a week keeps your streak.',
    attivitaTitolo: "Today's activities", attivitaNota: 'Tick what you did. Each activity is worth 10 points.',
    attivitaBase: [['Workout', 3], ['Healthy meals', 5], ['Bed on time', 5]],
    settimanaConta: (f, o) => `${f}/${o} this week`, togliAttivita: (n) => `Remove “${n}”?`,
    phAttivita: 'New activity', volteSett: 'Times per week',
    badgeTitolo: 'Milestones', badgeNuovo: (n) => `New milestone: ${n}`,
    badge: { primaNota: ['First note', 'Write your own card'], libroFinito: ['Book done', 'See every card of a book'],
      serie7: ['7 in a row', '7 reading days in a row'], serie30: ['30 in a row', '30 reading days in a row'],
      ripassi50: ['Memory', '50 reviews remembered'], note10: ['Author', '10 cards of your own'],
      settimane4: ['Consistency', '4 weeks completed'], attivita30: ['In shape', '30 activities done'], livello5: ['Halfway', 'Reach level 5'] },
    statistiche: 'Stats', puntiSettimana: 'Points per week', stGiorni: 'days read', stSchede: 'cards seen', stRipassi: 'reviews kept', stAttivita: 'activities',
  },
  es: {
    tabSentiero: 'Sendero', liv: 'Niv.', punti: 'puntos',
    tappe: ['Salida', 'Primer paso', 'Sendero', 'Bosque', 'Arroyo', 'Colina', 'Meseta', 'Cresta', 'Refugio', 'Cumbre'],
    nuovoLivello: (l, n) => `¡Nivel ${l}: ${n}!`, settimanaChiusa: 'Semana cumplida: +50 puntos',
    mancano: (n, t) => `Te faltan ${n} puntos para «${t}»`, vetta: 'Estás en la cumbre. Sigue caminando.',
    giorniFila: (n) => (n === 1 ? 'día de lectura seguido' : 'días de lectura seguidos'), riposoUsato: 'descanso de la semana usado',
    comePunti: 'Puntos: día de lectura 20 (× racha), repaso recordado 5, tu ficha 10, actividad 10, semana cumplida 50, ficha vista 1 (máx. 15 al día). Un día sin leer por semana no rompe la racha.',
    attivitaTitolo: 'Actividades de hoy', attivitaNota: 'Marca lo que hiciste. Cada actividad vale 10 puntos.',
    attivitaBase: [['Entrenamiento', 3], ['Comidas sanas', 5], ['A la cama a tiempo', 5]],
    settimanaConta: (f, o) => `${f}/${o} esta semana`, togliAttivita: (n) => `¿Quitar «${n}»?`,
    phAttivita: 'Nueva actividad', volteSett: 'Veces por semana',
    badgeTitolo: 'Logros', badgeNuovo: (n) => `Nuevo logro: ${n}`,
    badge: { primaNota: ['Primera nota', 'Escribe tu propia ficha'], libroFinito: ['Libro completo', 'Ve todas las fichas de un libro'],
      serie7: ['7 seguidos', '7 días de lectura seguidos'], serie30: ['30 seguidos', '30 días de lectura seguidos'],
      ripassi50: ['Memoria', '50 repasos recordados'], note10: ['Autor', '10 fichas tuyas'],
      settimane4: ['Constancia', '4 semanas cumplidas'], attivita30: ['En forma', '30 actividades hechas'], livello5: ['A mitad de camino', 'Llega al nivel 5'] },
    statistiche: 'Estadísticas', puntiSettimana: 'Puntos por semana', stGiorni: 'días leídos', stSchede: 'fichas vistas', stRipassi: 'repasos recordados', stAttivita: 'actividades',
  },
  pt: {
    tabSentiero: 'Trilha', liv: 'Nív.', punti: 'pontos',
    tappe: ['Partida', 'Primeiro passo', 'Trilha', 'Bosque', 'Riacho', 'Colina', 'Planalto', 'Crista', 'Refúgio', 'Cume'],
    nuovoLivello: (l, n) => `Nível ${l}: ${n}!`, settimanaChiusa: 'Semana concluída: +50 pontos',
    mancano: (n, t) => `Faltam ${n} pontos para “${t}”`, vetta: 'Você está no cume. Continue caminhando.',
    giorniFila: (n) => (n === 1 ? 'dia de leitura seguido' : 'dias de leitura seguidos'), riposoUsato: 'descanso da semana usado',
    comePunti: 'Pontos: dia de leitura 20 (× sequência), revisão lembrada 5, seu card 10, atividade 10, semana concluída 50, card visto 1 (máx. 15 por dia). Um dia sem ler por semana não quebra a sequência.',
    attivitaTitolo: 'Atividades de hoje', attivitaNota: 'Marque o que você fez. Cada atividade vale 10 pontos.',
    attivitaBase: [['Treino', 3], ['Refeições saudáveis', 5], ['Dormir no horário', 5]],
    settimanaConta: (f, o) => `${f}/${o} nesta semana`, togliAttivita: (n) => `Remover “${n}”?`,
    phAttivita: 'Nova atividade', volteSett: 'Vezes por semana',
    badgeTitolo: 'Conquistas', badgeNuovo: (n) => `Nova conquista: ${n}`,
    badge: { primaNota: ['Primeira nota', 'Escreva seu próprio card'], libroFinito: ['Livro concluído', 'Veja todos os cards de um livro'],
      serie7: ['7 seguidos', '7 dias de leitura seguidos'], serie30: ['30 seguidos', '30 dias de leitura seguidos'],
      ripassi50: ['Memória', '50 revisões lembradas'], note10: ['Autor', '10 cards seus'],
      settimane4: ['Constância', '4 semanas concluídas'], attivita30: ['Em forma', '30 atividades feitas'], livello5: ['Meio do caminho', 'Chegue ao nível 5'] },
    statistiche: 'Estatísticas', puntiSettimana: 'Pontos por semana', stGiorni: 'dias lidos', stSchede: 'cards vistos', stRipassi: 'revisões lembradas', stAttivita: 'atividades',
  },
  fr: {
    tabSentiero: 'Sentier', liv: 'Niv.', punti: 'points',
    tappe: ['Départ', 'Premier pas', 'Sentier', 'Forêt', 'Ruisseau', 'Colline', 'Plateau', 'Crête', 'Refuge', 'Sommet'],
    nuovoLivello: (l, n) => `Niveau ${l} : ${n} !`, settimanaChiusa: 'Semaine validée : +50 points',
    mancano: (n, t) => `Encore ${n} points jusqu'à « ${t} »`, vetta: 'Vous êtes au sommet. Continuez à marcher.',
    giorniFila: (n) => (n === 1 ? 'jour de lecture d’affilée' : 'jours de lecture d’affilée'), riposoUsato: 'repos de la semaine utilisé',
    comePunti: 'Points : jour de lecture 20 (× série), révision retenue 5, votre fiche 10, activité 10, semaine validée 50, fiche vue 1 (max 15 par jour). Un jour manqué par semaine ne casse pas la série.',
    attivitaTitolo: "Activités du jour", attivitaNota: 'Cochez ce que vous avez fait. Chaque activité vaut 10 points.',
    attivitaBase: [['Sport', 3], ['Repas sains', 5], ['Coucher à l’heure', 5]],
    settimanaConta: (f, o) => `${f}/${o} cette semaine`, togliAttivita: (n) => `Retirer « ${n} » ?`,
    phAttivita: 'Nouvelle activité', volteSett: 'Fois par semaine',
    badgeTitolo: 'Étapes', badgeNuovo: (n) => `Nouvelle étape : ${n}`,
    badge: { primaNota: ['Première note', 'Écrivez votre fiche'], libroFinito: ['Livre terminé', "Voyez toutes les fiches d'un livre"],
      serie7: ["7 d'affilée", '7 jours de lecture d’affilée'], serie30: ["30 d'affilée", '30 jours de lecture d’affilée'],
      ripassi50: ['Mémoire', '50 révisions retenues'], note10: ['Auteur', '10 fiches à vous'],
      settimane4: ['Régularité', '4 semaines validées'], attivita30: ['En forme', '30 activités faites'], livello5: ['Mi-chemin', 'Atteignez le niveau 5'] },
    statistiche: 'Statistiques', puntiSettimana: 'Points par semaine', stGiorni: 'jours lus', stSchede: 'fiches vues', stRipassi: 'révisions retenues', stAttivita: 'activités',
  },
};
for (const k in TESTI_LIVELLI) Object.assign(TESTI[k], TESTI_LIVELLI[k]);

// ---------- testi della libreria ----------
const TESTI_LIB = {
  it: { libreria: 'Libreria', indietro: '← Feed' },
  en: { libreria: 'Library', indietro: '← Feed' },
  es: { libreria: 'Biblioteca', indietro: '← Feed' },
  pt: { libreria: 'Biblioteca', indietro: '← Feed' },
  fr: { libreria: 'Bibliothèque', indietro: '← Fil' },
};
for (const k in TESTI_LIB) Object.assign(TESTI[k], TESTI_LIB[k]);

// ---------- testi della home ----------
const TESTI_HOME = {
  it: { tabHome: 'Home', leggiOra: 'Leggi ora', oggiFatto: 'Lettura di oggi fatta', oggiMancano: (n) => (n === 1 ? 'Ultima scheda per oggi' : `${n} schede per oggi`),
    libriFatti: 'libri finiti', schedeViste: 'schede viste', delPercorso: 'del percorso', continua: 'Continua a leggere', iniziaQui: 'Inizia da qui',
    libroCompletato: 'Libro completato', schedeDi: (v, t) => `${v} di ${t} schede lette`, leggi: 'Inizia a leggere', continuaLibro: 'Continua', rileggi: 'Rileggi' },
  en: { tabHome: 'Home', leggiOra: 'Read now', oggiFatto: "Today's reading done", oggiMancano: (n) => `${n} more cards today`,
    libriFatti: 'books done', schedeViste: 'cards seen', delPercorso: 'of the path', continua: 'Keep reading', iniziaQui: 'Start here',
    libroCompletato: 'Book completed!', schedeDi: (v, t) => `${v} of ${t} cards read`, leggi: 'Start reading', continuaLibro: 'Continue', rileggi: 'Read again' },
  es: { tabHome: 'Inicio', leggiOra: 'Leer ahora', oggiFatto: 'Lectura de hoy hecha', oggiMancano: (n) => `Faltan ${n} fichas hoy`,
    libriFatti: 'libros terminados', schedeViste: 'fichas vistas', delPercorso: 'del camino', continua: 'Sigue leyendo', iniziaQui: 'Empieza aquí',
    libroCompletato: '¡Libro completado!', schedeDi: (v, t) => `${v} de ${t} fichas leídas`, leggi: 'Empezar a leer', continuaLibro: 'Continuar', rileggi: 'Releer' },
  pt: { tabHome: 'Início', leggiOra: 'Ler agora', oggiFatto: 'Leitura de hoje feita', oggiMancano: (n) => `Faltam ${n} cards hoje`,
    libriFatti: 'livros concluídos', schedeViste: 'cards vistos', delPercorso: 'da trilha', continua: 'Continue lendo', iniziaQui: 'Comece aqui',
    libroCompletato: 'Livro concluído!', schedeDi: (v, t) => `${v} de ${t} cards lidos`, leggi: 'Começar a ler', continuaLibro: 'Continuar', rileggi: 'Reler' },
  fr: { tabHome: 'Accueil', leggiOra: 'Lire maintenant', oggiFatto: 'Lecture du jour faite', oggiMancano: (n) => `Encore ${n} fiches aujourd'hui`,
    libriFatti: 'livres terminés', schedeViste: 'fiches vues', delPercorso: 'du parcours', continua: 'Continuer la lecture', iniziaQui: 'Commencez ici',
    libroCompletato: 'Livre terminé !', schedeDi: (v, t) => `${v} fiches lues sur ${t}`, leggi: 'Commencer', continuaLibro: 'Continuer', rileggi: 'Relire' },
};
for (const k in TESTI_HOME) Object.assign(TESTI[k], TESTI_HOME[k]);

// ---------- testi schede ricche e interazioni ----------
const TESTI_EXTRA = {
  it: {
    storiaLabel: 'La storia', praticaLabel: 'In pratica', copiata: 'Scheda copiata',
    condividi: 'Condividi', idee: (n) => `${n} idee`,
    phStoria: 'Storia o esempio concreto (facoltativo)', phPratica: 'Un gesto concreto per provarla (facoltativo)',
  },
  en: {
    storiaLabel: 'The story', praticaLabel: 'In practice', copiata: 'Card copied',
    condividi: 'Share', idee: (n) => `${n} ideas`,
    phStoria: 'Story or concrete example (optional)', phPratica: 'Practical action in 1 sentence (optional)',
  },
  es: {
    storiaLabel: 'La historia', praticaLabel: 'En práctica', copiata: 'Ficha copiada',
    condividi: 'Compartir', idee: (n) => `${n} ideas`,
    phStoria: 'Historia o ejemplo concreto (opcional)', phPratica: 'Acción práctica en 1 frase (opcional)',
  },
  pt: {
    storiaLabel: 'A história', praticaLabel: 'Na prática', copiata: 'Card copiado',
    condividi: 'Compartilhar', idee: (n) => `${n} ideias`,
    phStoria: 'História ou exemplo concreto (opcional)', phPratica: 'Ação prática em 1 frase (opcional)',
  },
  fr: {
    storiaLabel: "L'histoire", praticaLabel: 'En pratique', copiata: 'Fiche copiée',
    condividi: 'Partager', idee: (n) => `${n} idées`,
    phStoria: 'Histoire ou exemple concret (facultatif)', phPratica: 'Action pratique en 1 phrase (facultatif)',
  },
};
for (const k in TESTI_EXTRA) Object.assign(TESTI[k], TESTI_EXTRA[k]);

// ---------- testi idea chiave e note personali ----------
const TESTI_NOTE = {
  it: {
    ideaLabel: "L'idea chiave", tuaNotaLabel: 'Il tuo appunto', appuntoBtn: 'Appunto',
    appuntoTitolo: 'Il tuo appunto', phAppunto: 'Un pensiero tuo, un episodio o dove provarla…',
    appuntoSalvato: 'Appunto salvato', appuntoTolto: 'Appunto rimosso',
    conAppunto: 'Con appunto', nuovaNota: '+ Nota', modificaNota: 'Modifica scheda',
    modifica: 'Modifica', elimina: 'Elimina', schedaAggiornata: 'Scheda aggiornata',
    schedaEliminata: 'Scheda eliminata', confermaElimina: 'Eliminare questa tua scheda?',
    espandi: 'Leggi la storia', riduci: 'Chiudi', giraScheda: 'Gira la scheda',
  },
  en: {
    ideaLabel: 'Key idea', tuaNotaLabel: 'Your note', appuntoBtn: 'Note',
    appuntoTitolo: 'Your note', phAppunto: 'Write a thought, your own example, or where to apply it…',
    appuntoSalvato: 'Note saved', appuntoTolto: 'Note removed',
    conAppunto: 'With notes', nuovaNota: '+ New note', modificaNota: 'Edit card',
    modifica: 'Edit', elimina: 'Delete', schedaAggiornata: 'Card updated',
    schedaEliminata: 'Card deleted', confermaElimina: 'Delete this card of yours?',
    espandi: 'Read story', riduci: 'Hide', giraScheda: 'Flip the card',
  },
  es: {
    ideaLabel: 'Idea clave', tuaNotaLabel: 'Tu nota', appuntoBtn: 'Nota',
    appuntoTitolo: 'Tu nota', phAppunto: 'Escribe una reflexión, tu propio ejemplo o dónde aplicarla…',
    appuntoSalvato: 'Nota guardada', appuntoTolto: 'Nota eliminada',
    conAppunto: 'Con nota', nuovaNota: '+ Nueva nota', modificaNota: 'Editar ficha',
    modifica: 'Editar', elimina: 'Eliminar', schedaAggiornata: 'Ficha actualizada',
    schedaEliminata: 'Ficha eliminada', confermaElimina: '¿Eliminar esta ficha tuya?',
    espandi: 'Leer historia', riduci: 'Ocultar', giraScheda: 'Gira la ficha',
  },
  pt: {
    ideaLabel: 'Ideia-chave', tuaNotaLabel: 'Sua nota', appuntoBtn: 'Nota',
    appuntoTitolo: 'Sua nota', phAppunto: 'Escreva um pensamento, um exemplo seu ou onde aplicar…',
    appuntoSalvato: 'Nota salva', appuntoTolto: 'Nota removida',
    conAppunto: 'Com nota', nuovaNota: '+ Nova nota', modificaNota: 'Editar card',
    modifica: 'Editar', elimina: 'Excluir', schedaAggiornata: 'Card atualizado',
    schedaEliminata: 'Card excluído', confermaElimina: 'Excluir este card seu?',
    espandi: 'Ler história', riduci: 'Ocultar', giraScheda: 'Vire o card',
  },
  fr: {
    ideaLabel: 'Idée clé', tuaNotaLabel: 'Votre note', appuntoBtn: 'Note',
    appuntoTitolo: 'Votre note', phAppunto: 'Écrivez une réflexion, un exemple personnel ou où l’appliquer…',
    appuntoSalvato: 'Note enregistrée', appuntoTolto: 'Note supprimée',
    conAppunto: 'Avec note', nuovaNota: '+ Nouvelle note', modificaNota: 'Modifier la fiche',
    modifica: 'Modifier', elimina: 'Supprimer', schedaAggiornata: 'Fiche mise à jour',
    schedaEliminata: 'Fiche supprimée', confermaElimina: 'Supprimer cette fiche personnelle ?',
    espandi: "Lire l'histoire", riduci: 'Réduire', giraScheda: 'Retourner la fiche',
  },
};
for (const k in TESTI_NOTE) Object.assign(TESTI[k], TESTI_NOTE[k]);

// ---------- sessione da 15 minuti, ascolto, percorsi (v16) ----------
const TESTI_V16 = {
  it: {
    sessioneBtn: '15 min', sessioneTitolo: 'Sessione di lettura da 15 minuti', sessioneAvviata: 'Sessione avviata: 15 minuti',
    sessioneFatta: '15 minuti di lettura: giorno segnato', sessioneFine: 'Termina', sessionePausa: 'In pausa',
    sessioneConferma: 'Terminare la sessione? Il tempo fatto non conta.',
    ascolta: 'Ascolta', fermaAscolto: 'Ferma', nienteVoce: 'Il telefono non ha una voce per questa lingua',
    percorsi: 'Percorsi', percorso: 'Percorso', percorsoLibri: (f, n) => `${f}/${n} libri`,
    percorsoInizia: 'Inizia il percorso', percorsoContinua: 'Continua il percorso', percorsoFatto: 'Percorso completato',
  },
  en: {
    sessioneBtn: '15 min', sessioneTitolo: '15-minute reading session', sessioneAvviata: 'Session started: 15 minutes',
    sessioneFatta: '15 minutes of reading: day marked', sessioneFine: 'End', sessionePausa: 'Paused',
    sessioneConferma: 'End the session? Time so far will not count.',
    ascolta: 'Listen', fermaAscolto: 'Stop', nienteVoce: 'Your phone has no voice for this language',
    percorsi: 'Paths', percorso: 'Path', percorsoLibri: (f, n) => `${f}/${n} books`,
    percorsoInizia: 'Start the path', percorsoContinua: 'Continue the path', percorsoFatto: 'Path completed',
  },
  es: {
    sessioneBtn: '15 min', sessioneTitolo: 'Sesión de lectura de 15 minutos', sessioneAvviata: 'Sesión iniciada: 15 minutos',
    sessioneFatta: '15 minutos de lectura: día marcado', sessioneFine: 'Terminar', sessionePausa: 'En pausa',
    sessioneConferma: '¿Terminar la sesión? El tiempo hecho no cuenta.',
    ascolta: 'Escuchar', fermaAscolto: 'Parar', nienteVoce: 'El teléfono no tiene voz para este idioma',
    percorsi: 'Rutas', percorso: 'Ruta', percorsoLibri: (f, n) => `${f}/${n} libros`,
    percorsoInizia: 'Empezar la ruta', percorsoContinua: 'Seguir la ruta', percorsoFatto: 'Ruta completada',
  },
  pt: {
    sessioneBtn: '15 min', sessioneTitolo: 'Sessão de leitura de 15 minutos', sessioneAvviata: 'Sessão iniciada: 15 minutos',
    sessioneFatta: '15 minutos de leitura: dia marcado', sessioneFine: 'Encerrar', sessionePausa: 'Em pausa',
    sessioneConferma: 'Encerrar a sessão? O tempo feito não conta.',
    ascolta: 'Ouvir', fermaAscolto: 'Parar', nienteVoce: 'O telefone não tem voz para este idioma',
    percorsi: 'Trilhas', percorso: 'Trilha', percorsoLibri: (f, n) => `${f}/${n} livros`,
    percorsoInizia: 'Começar a trilha', percorsoContinua: 'Continuar a trilha', percorsoFatto: 'Trilha concluída',
  },
  fr: {
    sessioneBtn: '15 min', sessioneTitolo: 'Session de lecture de 15 minutes', sessioneAvviata: 'Session lancée : 15 minutes',
    sessioneFatta: '15 minutes de lecture : jour validé', sessioneFine: 'Terminer', sessionePausa: 'En pause',
    sessioneConferma: 'Terminer la session ? Le temps passé ne compte pas.',
    ascolta: 'Écouter', fermaAscolto: 'Arrêter', nienteVoce: 'Le téléphone n’a pas de voix pour cette langue',
    percorsi: 'Parcours', percorso: 'Parcours', percorsoLibri: (f, n) => `${f}/${n} livres`,
    percorsoInizia: 'Commencer le parcours', percorsoContinua: 'Continuer le parcours', percorsoFatto: 'Parcours terminé',
  },
};
for (const k in TESTI_V16) Object.assign(TESTI[k], TESTI_V16[k]);

// ---------- ricerca, velocità della voce, promemoria (v17) ----------
const TESTI_V17 = {
  it: {
    cercaPh: 'Cerca un\'idea, un libro, un tema…', cercaVuoto: 'Scrivi almeno due lettere. Cerca anche nei tuoi appunti.',
    cercaTrovate: (n) => (n >= 60 ? 'Le 60 schede più vicine' : n === 1 ? '1 scheda' : `${n} schede`), cercaNiente: 'Nessuna scheda trovata',
    inAscolto: 'In ascolto', velocitaVoce: 'Velocità della voce',
    promTitolo: 'Promemoria', promNota: 'Senda non può suonare da sola: il promemoria lo mette il calendario del telefono, con un evento che si ripete e apre l\'app.',
    promOra: 'Ora', promFeriali: 'Lun-ven', promTutti: 'Tutti i giorni', promGoogle: 'Aggiungi a Google Calendar', promIcs: 'Altro calendario (.ics)',
    promFatto: 'Salva l\'evento nel calendario', promTitoloEvento: 'Senda: 15 minuti di lettura', promTestoEvento: 'Apri Senda e fai la sessione da 15 minuti:',
  },
  en: {
    cercaPh: 'Search an idea, a book, a topic…', cercaVuoto: 'Type at least two letters. Your notes are searched too.',
    cercaTrovate: (n) => (n >= 60 ? 'The 60 closest cards' : n === 1 ? '1 card' : `${n} cards`), cercaNiente: 'No cards found',
    inAscolto: 'Listening', velocitaVoce: 'Voice speed',
    promTitolo: 'Reminder', promNota: 'Senda cannot ring on its own: your phone calendar does it, with a repeating event that opens the app.',
    promOra: 'Time', promFeriali: 'Mon-Fri', promTutti: 'Every day', promGoogle: 'Add to Google Calendar', promIcs: 'Other calendar (.ics)',
    promFatto: 'Save the event in your calendar', promTitoloEvento: 'Senda: 15 minutes of reading', promTestoEvento: 'Open Senda and do the 15-minute session:',
  },
  es: {
    cercaPh: 'Busca una idea, un libro, un tema…', cercaVuoto: 'Escribe al menos dos letras. También busca en tus notas.',
    cercaTrovate: (n) => (n >= 60 ? 'Las 60 fichas más cercanas' : n === 1 ? '1 ficha' : `${n} fichas`), cercaNiente: 'No se encontraron fichas',
    inAscolto: 'Escuchando', velocitaVoce: 'Velocidad de la voz',
    promTitolo: 'Recordatorio', promNota: 'Senda no puede sonar sola: lo hace el calendario del teléfono, con un evento que se repite y abre la app.',
    promOra: 'Hora', promFeriali: 'Lun-vie', promTutti: 'Todos los días', promGoogle: 'Añadir a Google Calendar', promIcs: 'Otro calendario (.ics)',
    promFatto: 'Guarda el evento en el calendario', promTitoloEvento: 'Senda: 15 minutos de lectura', promTestoEvento: 'Abre Senda y haz la sesión de 15 minutos:',
  },
  pt: {
    cercaPh: 'Busque uma ideia, um livro, um tema…', cercaVuoto: 'Digite pelo menos duas letras. Também busca nas suas notas.',
    cercaTrovate: (n) => (n >= 60 ? 'Os 60 cards mais próximos' : n === 1 ? '1 card' : `${n} cards`), cercaNiente: 'Nenhum card encontrado',
    inAscolto: 'Ouvindo', velocitaVoce: 'Velocidade da voz',
    promTitolo: 'Lembrete', promNota: 'O Senda não toca sozinho: o calendário do telefone faz isso, com um evento que se repete e abre o app.',
    promOra: 'Hora', promFeriali: 'Seg-sex', promTutti: 'Todos os dias', promGoogle: 'Adicionar ao Google Agenda', promIcs: 'Outro calendário (.ics)',
    promFatto: 'Salve o evento no calendário', promTitoloEvento: 'Senda: 15 minutos de leitura', promTestoEvento: 'Abra o Senda e faça a sessão de 15 minutos:',
  },
  fr: {
    cercaPh: 'Chercher une idée, un livre, un thème…', cercaVuoto: 'Tapez au moins deux lettres. Vos notes sont aussi cherchées.',
    cercaTrovate: (n) => (n >= 60 ? 'Les 60 fiches les plus proches' : n === 1 ? '1 fiche' : `${n} fiches`), cercaNiente: 'Aucune fiche trouvée',
    inAscolto: 'Écoute en cours', velocitaVoce: 'Vitesse de la voix',
    promTitolo: 'Rappel', promNota: 'Senda ne peut pas sonner seule : le calendrier du téléphone s’en charge, avec un événement répété qui ouvre l’app.',
    promOra: 'Heure', promFeriali: 'Lun-ven', promTutti: 'Tous les jours', promGoogle: 'Ajouter à Google Agenda', promIcs: 'Autre agenda (.ics)',
    promFatto: 'Enregistrez l’événement dans l’agenda', promTitoloEvento: 'Senda : 15 minutes de lecture', promTestoEvento: 'Ouvrez Senda et faites la session de 15 minutes :',
  },
};
for (const k in TESTI_V17) Object.assign(TESTI[k], TESTI_V17[k]);

// ---------- riepilogo della settimana (v20) ----------
const TESTI_V20 = {
  it: {
    rpPronto: 'Il riepilogo della tua settimana', rpProntoSub: (g, s) => `${g} ${g === 1 ? 'giorno' : 'giorni'} di lettura, ${s} schede. Guardalo.`,
    rpIntro: 'La tua<br>settimana<br>su Senda', rpPausa: 'Settimana<br>di pausa', rpPausaSub: 'Capita. Lunedì si riparte: bastano 15 minuti in metro.',
    rpGiorniSu: 'Giorni di lettura', rpObiettivo: 'Obiettivo centrato: almeno 5 giorni su 7.', rpMancano: (n) => `Per l'obiettivo di 5 giorni ne ${n === 1 ? 'è mancato 1' : `sono mancati ${n}`}.`,
    rpNumeriSu: 'In numeri', rpSchede: 'schede lette', rpMinuti: 'minuti nel Feed', rpSessioni: 'sessioni da 15 minuti', rpSalvate: 'schede salvate', rpRipassi: 'ripassi fatti',
    rpLibroSu: 'Il libro della settimana', rpLibroN: (n, t) => `${n} ${n === 1 ? 'scheda letta' : 'schede lette'} di questo libro${t > 1 ? `, ${t} libri aperti in tutto` : ''}`,
    rpIdeaSu: "L'idea da portarti dietro", rpPuntiSu: 'Punti della settimana', rpPunti: 'punti', rpSerie: (n) => `${n} ${n === 1 ? 'giorno' : 'giorni'} di fila`,
    rpProssima: 'La prossima settimana: 15 minuti al giorno, 5 giorni su 7.', rpChiudi: 'Chiudi', rpApri: 'Riepilogo della settimana',
  },
  en: {
    rpPronto: 'Your week in review', rpProntoSub: (g, s) => `${g} reading ${g === 1 ? 'day' : 'days'}, ${s} cards. Take a look.`,
    rpIntro: 'Your<br>week<br>on Senda', rpPausa: 'A week<br>off', rpPausaSub: 'It happens. Monday you start again: 15 minutes are enough.',
    rpGiorniSu: 'Reading days', rpObiettivo: 'Goal reached: at least 5 days out of 7.', rpMancano: (n) => `${n} more ${n === 1 ? 'day' : 'days'} would have hit the 5-day goal.`,
    rpNumeriSu: 'By the numbers', rpSchede: 'cards read', rpMinuti: 'minutes in the Feed', rpSessioni: '15-minute sessions', rpSalvate: 'cards saved', rpRipassi: 'reviews done',
    rpLibroSu: 'Book of the week', rpLibroN: (n, t) => `${n} ${n === 1 ? 'card' : 'cards'} read from this book${t > 1 ? `, ${t} books opened in all` : ''}`,
    rpIdeaSu: 'The idea to keep', rpPuntiSu: 'Points this week', rpPunti: 'points', rpSerie: (n) => `${n} ${n === 1 ? 'day' : 'days'} in a row`,
    rpProssima: 'Next week: 15 minutes a day, 5 days out of 7.', rpChiudi: 'Close', rpApri: 'Week in review',
  },
  es: {
    rpPronto: 'El resumen de tu semana', rpProntoSub: (g, s) => `${g} ${g === 1 ? 'día' : 'días'} de lectura, ${s} fichas. Míralo.`,
    rpIntro: 'Tu<br>semana<br>en Senda', rpPausa: 'Semana<br>de pausa', rpPausaSub: 'Pasa. El lunes se vuelve a empezar: bastan 15 minutos.',
    rpGiorniSu: 'Días de lectura', rpObiettivo: 'Objetivo cumplido: al menos 5 días de 7.', rpMancano: (n) => `Para el objetivo de 5 días ${n === 1 ? 'faltó 1' : `faltaron ${n}`}.`,
    rpNumeriSu: 'En números', rpSchede: 'fichas leídas', rpMinuti: 'minutos en el Feed', rpSessioni: 'sesiones de 15 minutos', rpSalvate: 'fichas guardadas', rpRipassi: 'repasos hechos',
    rpLibroSu: 'El libro de la semana', rpLibroN: (n, t) => `${n} ${n === 1 ? 'ficha leída' : 'fichas leídas'} de este libro${t > 1 ? `, ${t} libros abiertos en total` : ''}`,
    rpIdeaSu: 'La idea para llevarte', rpPuntiSu: 'Puntos de la semana', rpPunti: 'puntos', rpSerie: (n) => `${n} ${n === 1 ? 'día' : 'días'} seguidos`,
    rpProssima: 'La próxima semana: 15 minutos al día, 5 días de 7.', rpChiudi: 'Cerrar', rpApri: 'Resumen de la semana',
  },
  pt: {
    rpPronto: 'O resumo da sua semana', rpProntoSub: (g, s) => `${g} ${g === 1 ? 'dia' : 'dias'} de leitura, ${s} cards. Veja.`,
    rpIntro: 'A sua<br>semana<br>no Senda', rpPausa: 'Semana<br>de pausa', rpPausaSub: 'Acontece. Segunda-feira recomeça: 15 minutos bastam.',
    rpGiorniSu: 'Dias de leitura', rpObiettivo: 'Meta cumprida: pelo menos 5 dias de 7.', rpMancano: (n) => `Para a meta de 5 dias ${n === 1 ? 'faltou 1' : `faltaram ${n}`}.`,
    rpNumeriSu: 'Em números', rpSchede: 'cards lidos', rpMinuti: 'minutos no Feed', rpSessioni: 'sessões de 15 minutos', rpSalvate: 'cards salvos', rpRipassi: 'revisões feitas',
    rpLibroSu: 'O livro da semana', rpLibroN: (n, t) => `${n} ${n === 1 ? 'card lido' : 'cards lidos'} deste livro${t > 1 ? `, ${t} livros abertos no total` : ''}`,
    rpIdeaSu: 'A ideia para levar', rpPuntiSu: 'Pontos da semana', rpPunti: 'pontos', rpSerie: (n) => `${n} ${n === 1 ? 'dia' : 'dias'} seguidos`,
    rpProssima: 'Na próxima semana: 15 minutos por dia, 5 dias de 7.', rpChiudi: 'Fechar', rpApri: 'Resumo da semana',
  },
  fr: {
    rpPronto: 'Le bilan de votre semaine', rpProntoSub: (g, s) => `${g} ${g === 1 ? 'jour' : 'jours'} de lecture, ${s} fiches. Regardez.`,
    rpIntro: 'Votre<br>semaine<br>sur Senda', rpPausa: 'Semaine<br>de pause', rpPausaSub: 'Ça arrive. Lundi on reprend : 15 minutes suffisent.',
    rpGiorniSu: 'Jours de lecture', rpObiettivo: 'Objectif atteint : au moins 5 jours sur 7.', rpMancano: (n) => `Il ${n === 1 ? 'a manqué 1 jour' : `a manqué ${n} jours`} pour l’objectif de 5.`,
    rpNumeriSu: 'En chiffres', rpSchede: 'fiches lues', rpMinuti: 'minutes dans le Feed', rpSessioni: 'sessions de 15 minutes', rpSalvate: 'fiches enregistrées', rpRipassi: 'révisions faites',
    rpLibroSu: 'Le livre de la semaine', rpLibroN: (n, t) => `${n} ${n === 1 ? 'fiche lue' : 'fiches lues'} de ce livre${t > 1 ? `, ${t} livres ouverts en tout` : ''}`,
    rpIdeaSu: 'L’idée à garder', rpPuntiSu: 'Points de la semaine', rpPunti: 'points', rpSerie: (n) => `${n} ${n === 1 ? 'jour' : 'jours'} d’affilée`,
    rpProssima: 'La semaine prochaine : 15 minutes par jour, 5 jours sur 7.', rpChiudi: 'Fermer', rpApri: 'Bilan de la semaine',
  },
};
for (const k in TESTI_V20) Object.assign(TESTI[k], TESTI_V20[k]);

// ---------- suoni ed effetti (v21) ----------
const TESTI_V21 = {
  it: { suoni: 'Suoni', suoniNota: 'Brevi, quando giri una scheda, salvi o sali di livello. Seguono il volume del telefono.', livelloNuovo: 'Livello nuovo' },
  en: { suoni: 'Sounds', suoniNota: 'Short ones, when you flip a card, save it or level up. They follow your phone volume.', livelloNuovo: 'New level' },
  es: { suoni: 'Sonidos', suoniNota: 'Breves, al girar una ficha, guardarla o subir de nivel. Siguen el volumen del teléfono.', livelloNuovo: 'Nuevo nivel' },
  pt: { suoni: 'Sons', suoniNota: 'Curtos, quando você vira um card, salva ou sobe de nível. Seguem o volume do celular.', livelloNuovo: 'Novo nível' },
  fr: { suoni: 'Sons', suoniNota: 'Courts, quand vous retournez une fiche, l’enregistrez ou montez de niveau. Ils suivent le volume du téléphone.', livelloNuovo: 'Nouveau niveau' },
};
for (const k in TESTI_V21) Object.assign(TESTI[k], TESTI_V21[k]);
