"""Texts of ai-automation.html (owner 2026-12-24), built by systems.py after the system pages.

Rules:
- The page opens with 3D model design, on the owner's two build videos (our own test parts), then what AI
  can do per sector. Sectors are possibilities: worded "can", no figures, never as delivered work.
- Never "instant", "without parameters" or that AI replaces the check: AI proposes, fixed rules check, the
  engineer approves.
- No AI model or vendor names, no prices, no client names.
"""
from systems_data import T3, SYSTEMS

DOSSIER = next(s for s in SYSTEMS if s['slug'] == 'standalone')['T']
SECTORS = 6


def sectors(rows):
    out = {}
    for i, (t, a, b) in enumerate(rows, 1):
        out.update({f'sy.k{i}_t': t, f'sy.k{i}_a': a, f'sy.k{i}_b': b})
    return out


T = T3(
 {'_title': 'AidedCAM - AI στις διαδικασίες σας: 3D μοντέλα, προσφορές, έγγραφα',
  '_description': 'Ενσωματώνουμε AI σε λογισμικό στα μέτρα σας, για βιομηχανία και κατασκευές: σχεδιασμός 3D μοντέλων, ανάγνωση σχεδίων, παραγγελιών και εκθέσεων, προσφορές. Η AI προτείνει, ο μηχανικός σας εγκρίνει.',
  'case.label': 'Ενσωμάτωση AI · Βιομηχανία και κατασκευές',
  'case.title': 'AI μέσα στη δουλειά σας. <strong>Με τους δικούς σας κανόνες.</strong>',
  'case.lead': 'Βάζουμε AI στο λογισμικό που φτιάχνουμε για εσάς, μέσα στα προγράμματα που ήδη χρησιμοποιείτε ή σε δική σας εφαρμογή. Κάνει την πρώτη δουλειά, και ο άνθρωπός σας ελέγχει και εγκρίνει.',
  'sy.design_title': 'Σχεδιάστε τα 3D μοντέλα σας με AI',
  'sy.design_d': 'Περιγράφετε το κομμάτι και η AI χτίζει το μοντέλο βήμα βήμα, με διαστάσεις. Βλέπετε πώς φτιάχτηκε και αλλάζετε ό,τι χρειάζεται. Σε δική σας λύση, ακολουθεί τα πρότυπα της εταιρείας σας.',
  'sy.v1_t': 'Μήτρα διέλασης, σε 13 βήματα',
  'sy.v1_d': 'Από τον στρογγυλό κύλινδρο χάλυβα ως τα ανοίγματα ροής, τον πυρήνα, τις βίδες και τη χάραξη. Κάθε βήμα έχει το όνομα και τις διαστάσεις του.',
  'sy.v2_t': 'Από μια γλάστρα στο καλούπι της',
  'sy.v2_d': 'Πρώτα το προϊόν, μετά ο πυρήνας, η κοιλότητα με τα κανάλια ψύξης και η συναρμολόγηση, ως τον κύκλο έγχυσης.',
  'sy.design_note': 'Δοκιμαστικά κομμάτια, σε γρήγορη αναπαραγωγή. Πριν από την παραγωγή, το μοντέλο το ελέγχει μηχανικός.',
  'sy.sect_title': 'Τι μπορεί να κάνει η AI στον κλάδο σας',
  'sy.sect_ask': 'Δεν βλέπετε τον κλάδο σας; Περιγράψτε μας τη δουλειά',
  **sectors([
   ('Μηχανουργεία', 'Διαβάζει το σχέδιο και το email του πελάτη και ετοιμάζει προσχέδιο προσφοράς με τις δικές σας τιμές', 'Βρίσκει παρόμοια κομμάτια που έχετε ήδη κατασκευάσει'),
   ('Καλούπια και μήτρες', 'Σχεδιάζει το πρώτο 3D μοντέλο από την περιγραφή σας', 'Σημειώνει στο σχέδιο ό,τι δεν ακολουθεί τους κανόνες σας, πριν από την κατεργασία'),
   ('Μεταλλικές κατασκευές', 'Βγάζει λίστες υλικών από σχέδια και προδιαγραφές', 'Αντιστοιχίζει τα πιστοποιητικά υλικών με τα κομμάτια τους'),
   ('Τεχνικά γραφεία και κατασκευές', 'Συνδέει κάθε εύρημα μιας έκθεσης με το στοιχείο του στο μοντέλο BIM', 'Βρίσκει την απάντηση μέσα σε μελέτες και προδιαγραφές και δείχνει τη σελίδα'),
   ('Βιομηχανικός εξοπλισμός', 'Απαντά στους τεχνικούς από τα δικά σας εγχειρίδια', 'Ετοιμάζει τεχνικά έγγραφα και μεταφράσεις για έλεγχο'),
   ('Γραφείο και παραγωγή', 'Περνά τις παραγγελίες από email και PDF στο πρόγραμμά σας', 'Συνοψίζει τι καθυστερεί και τι περιμένει έγκριση'),
  ]),
  'sy.frame': 'Στην εταιρεία σας', 'sy.link': 'AI',
  'sy.n1_t': 'Τα δεδομένα σας', 'sy.n1_d': 'Σχέδια, μοντέλα, παραγγελίες, εκθέσεις και οι κανόνες της εταιρείας σας.',
  'sy.n2_t': 'Το λογισμικό της AidedCAM', 'sy.n2_d': 'Δίνει στην AI ό,τι χρειάζεται για τη δουλειά και ελέγχει την απάντησή της με τους κανόνες σας.',
  'sy.n3_t': 'Το μοντέλο AI', 'sy.n3_d': 'Διαβάζει, σχεδιάζει ή γράφει το προσχέδιο. Μπορεί να τρέχει και στους δικούς σας υπολογιστές.',
  'sy.n4_t': 'Ο άνθρωπός σας εγκρίνει', 'sy.n4_d': 'Βλέπει την πρόταση, τη διορθώνει αν χρειάζεται, και μόνο τότε προχωρά.',
  'sy.use_title': 'Ο έλεγχος μένει σε εσάς',
  'sy.u1_t': 'Η AI προτείνει', 'sy.u1_d': 'Ό,τι βγάζει είναι πρόταση, όχι τελικό αποτέλεσμα.',
  'sy.u2_t': 'Οι κανόνες ελέγχουν', 'sy.u2_d': 'Διαστάσεις, τιμές και πρότυπα ελέγχονται από κανονικό λογισμικό, όχι από την AI.',
  'sy.u3_t': 'Ο μηχανικός εγκρίνει', 'sy.u3_d': 'Τίποτα δεν προχωρά χωρίς άνθρωπο που το είδε.',
  'sy.poss_title': 'Και στα έγγραφα',
  'sy.faq_lic_q': 'Μπορεί η AI να κάνει λάθος;',
  'sy.faq_lic_a': 'Ναι. Γι’ αυτό ό,τι βγάζει περνά από κανόνες ελέγχου και από τον άνθρωπό σας πριν χρησιμοποιηθεί.',
  'sy.faq_data_q': 'Φεύγουν τα αρχεία μας από την εταιρεία;',
  'sy.faq_data_a': 'Δεν χρειάζεται. Η AI μπορεί να τρέχει στους δικούς σας υπολογιστές. Αν μια δουλειά χρειάζεται υπηρεσία cloud, το συμφωνούμε μαζί σας πριν ξεκινήσουμε.',
  'sy.faq_cost_q': 'Ποιος πληρώνει τη χρήση της AI;',
  'sy.faq_cost_a': 'Εσείς. Αν μια λύση χρησιμοποιεί υπηρεσία AI με χρέωση, τα έξοδα χρήσης δεν περιλαμβάνονται στη συνδρομή μας. Σας λέμε πόσο περίπου θα είναι πριν ξεκινήσουμε.',
  'sy.out_title': 'Ποια δουλειά θέλετε <strong>να αναλάβει πρώτα η AI;</strong>',
  'sy.out_text': 'Πείτε μας ποια είναι. Θα απαντήσουμε εντός 48 ωρών με το πώς θα τη φτιάχναμε, ή αν δεν χρειάζεται AI.'},
 {'_title': 'AidedCAM - AI in your processes: 3D models, quotes, documents',
  '_description': 'We build AI into software made for your company, for manufacturing and construction: 3D model design, reading drawings, orders and reports, quotes. AI proposes, your engineer approves.',
  'case.label': 'AI integration · Manufacturing and construction',
  'case.title': 'AI inside your work. <strong>By your own rules.</strong>',
  'case.lead': 'We put AI in the software we build for you, inside the programs you already use or in an application of your own. It does the first pass, and your people check and approve.',
  'sy.design_title': 'Design your 3D models with AI',
  'sy.design_d': 'You describe the part and AI builds the model step by step, with dimensions. You see how it was made and change what you need. In your own solution, it follows your company’s standards.',
  'sy.v1_t': 'An extrusion die, in 13 steps',
  'sy.v1_d': 'From a round steel blank to the portholes, the core, the screws and the engraving. Every step has its name and its dimensions.',
  'sy.v2_t': 'From a flower pot to its mould',
  'sy.v2_d': 'First the product, then the core, the cavity with its cooling channels and the assembly, through to a moulding cycle.',
  'sy.design_note': 'Test parts, played at speed. Before production, an engineer checks the model.',
  'sy.sect_title': 'What AI can do in your sector',
  'sy.sect_ask': 'Don’t see your sector? Describe the job to us',
  **sectors([
   ('Machine shops', 'Reads the customer’s drawing and email and drafts a quote with your own rates', 'Finds similar parts you have already made'),
   ('Moulds and dies', 'Designs the first 3D model from your description', 'Marks what breaks your design rules, before machining'),
   ('Steel and metal structures', 'Takes material lists out of drawings and specifications', 'Matches material certificates to their parts'),
   ('Engineering offices and construction', 'Links each finding of a report to its element in the BIM model', 'Finds the answer in studies and specifications and shows the page'),
   ('Industrial equipment', 'Answers technicians from your own manuals', 'Prepares technical documents and translations for review'),
   ('Office and production', 'Moves orders from email and PDF into your system', 'Sums up what is late and what is waiting for approval'),
  ]),
  'sy.frame': 'In your company', 'sy.link': 'AI',
  'sy.n1_t': 'Your data', 'sy.n1_d': 'Drawings, models, orders, reports and your company’s rules.',
  'sy.n2_t': 'The AidedCAM software', 'sy.n2_d': 'Gives AI what it needs for the job and checks its answer against your rules.',
  'sy.n3_t': 'The AI model', 'sy.n3_d': 'Reads, designs or writes the draft. It can also run on your own computers.',
  'sy.n4_t': 'Your people approve', 'sy.n4_d': 'They see the proposal, correct it if needed, and only then does it go on.',
  'sy.use_title': 'You stay in control',
  'sy.u1_t': 'AI proposes', 'sy.u1_d': 'What it produces is a proposal, not a final result.',
  'sy.u2_t': 'Rules check', 'sy.u2_d': 'Dimensions, prices and standards are checked by ordinary software, not by AI.',
  'sy.u3_t': 'Your engineer approves', 'sy.u3_d': 'Nothing goes on without a person who has seen it.',
  'sy.poss_title': 'With documents too',
  'sy.faq_lic_q': 'Can AI make mistakes?',
  'sy.faq_lic_a': 'Yes. That is why everything it produces goes through checking rules and through your own people before it is used.',
  'sy.faq_data_q': 'Do our files leave the company?',
  'sy.faq_data_a': 'They don’t have to. AI can run on your own computers. If a job needs a cloud service, we agree it with you before we start.',
  'sy.faq_cost_q': 'Who pays for AI use?',
  'sy.faq_cost_a': 'You do. If a solution uses a paid AI service, its running costs are not included in our subscription. We tell you roughly how much before we start.',
  'sy.out_title': 'Which job should <strong>AI take on first?</strong>',
  'sy.out_text': 'Tell us which one. We reply within 48 hours with how we would build it, or whether it needs AI at all.'},
 {'_title': 'AidedCAM - AI nei vostri processi: modelli 3D, preventivi, documenti',
  '_description': 'Integriamo l’AI nel software su misura per la vostra azienda, per industria e costruzioni: progettazione di modelli 3D, lettura di disegni, ordini e verbali, preventivi. L’AI propone, il vostro ingegnere approva.',
  'case.label': 'Integrazione AI · Industria e costruzioni',
  'case.title': 'L’AI dentro il vostro lavoro. <strong>Con le vostre regole.</strong>',
  'case.lead': 'Mettiamo l’AI nel software che costruiamo per voi, dentro i programmi che usate già o in un’applicazione vostra. Fa il primo passaggio, e le vostre persone controllano e approvano.',
  'sy.design_title': 'Progettate i vostri modelli 3D con l’AI',
  'sy.design_d': 'Descrivete il pezzo e l’AI costruisce il modello passo dopo passo, con le quote. Vedete come è stato fatto e cambiate ciò che serve. Nella vostra soluzione, segue gli standard della vostra azienda.',
  'sy.v1_t': 'Una matrice di estrusione, in 13 passi',
  'sy.v1_d': 'Dal grezzo tondo in acciaio alle luci di passaggio, al nucleo, alle viti e all’incisione. Ogni passo ha il suo nome e le sue quote.',
  'sy.v2_t': 'Da un vaso al suo stampo',
  'sy.v2_d': 'Prima il prodotto, poi il maschio, la cavità con i canali di raffreddamento e l’assieme, fino al ciclo di stampaggio.',
  'sy.design_note': 'Pezzi di prova, riprodotti a velocità aumentata. Prima della produzione, un ingegnere controlla il modello.',
  'sy.sect_title': 'Cosa può fare l’AI nel vostro settore',
  'sy.sect_ask': 'Non vedete il vostro settore? Descriveteci il lavoro',
  **sectors([
   ('Officine meccaniche', 'Legge il disegno e l’email del cliente e prepara una bozza di preventivo con le vostre tariffe', 'Trova pezzi simili che avete già prodotto'),
   ('Stampi e matrici', 'Progetta il primo modello 3D dalla vostra descrizione', 'Segnala ciò che non rispetta le vostre regole, prima della lavorazione'),
   ('Carpenteria metallica', 'Ricava le liste materiali da disegni e capitolati', 'Abbina i certificati dei materiali ai loro pezzi'),
   ('Studi tecnici e costruzioni', 'Collega ogni rilievo di un verbale al suo elemento nel modello BIM', 'Trova la risposta in progetti e capitolati e mostra la pagina'),
   ('Impianti e macchinari', 'Risponde ai tecnici partendo dai vostri manuali', 'Prepara documenti tecnici e traduzioni da revisionare'),
   ('Ufficio e produzione', 'Porta gli ordini da email e PDF nel vostro programma', 'Riassume cosa è in ritardo e cosa aspetta approvazione'),
  ]),
  'sy.frame': 'Nella vostra azienda', 'sy.link': 'AI',
  'sy.n1_t': 'I vostri dati', 'sy.n1_d': 'Disegni, modelli, ordini, verbali e le regole della vostra azienda.',
  'sy.n2_t': 'Il software di AidedCAM', 'sy.n2_d': 'Dà all’AI ciò che serve per il lavoro e controlla la risposta con le vostre regole.',
  'sy.n3_t': 'Il modello AI', 'sy.n3_d': 'Legge, progetta o scrive la bozza. Può girare anche sui vostri computer.',
  'sy.n4_t': 'Le vostre persone approvano', 'sy.n4_d': 'Vedono la proposta, la correggono se serve, e solo allora si va avanti.',
  'sy.use_title': 'Il controllo resta a voi',
  'sy.u1_t': 'L’AI propone', 'sy.u1_d': 'Ciò che produce è una proposta, non un risultato finale.',
  'sy.u2_t': 'Le regole controllano', 'sy.u2_d': 'Quote, prezzi e standard li controlla un software normale, non l’AI.',
  'sy.u3_t': 'Il vostro ingegnere approva', 'sy.u3_d': 'Nulla va avanti senza una persona che l’abbia visto.',
  'sy.poss_title': 'Anche con i documenti',
  'sy.faq_lic_q': 'L’AI può sbagliare?',
  'sy.faq_lic_a': 'Sì. Per questo tutto ciò che produce passa dalle regole di controllo e dalle vostre persone prima di essere usato.',
  'sy.faq_data_q': 'I nostri file escono dall’azienda?',
  'sy.faq_data_a': 'Non è necessario. L’AI può girare sui vostri computer. Se un lavoro richiede un servizio cloud, lo concordiamo con voi prima di iniziare.',
  'sy.faq_cost_q': 'Chi paga l’uso dell’AI?',
  'sy.faq_cost_a': 'Voi. Se una soluzione usa un servizio AI a pagamento, i costi d’uso non sono inclusi nel nostro abbonamento. Vi diciamo quanto saranno all’incirca prima di iniziare.',
  'sy.out_title': 'Quale lavoro volete <strong>affidare per primo all’AI?</strong>',
  'sy.out_text': 'Diteci quale. Rispondiamo entro 48 ore con come lo costruiremmo, o se l’AI non serve.'})
for _l in T:          # the element dossier card says the same here as on standalone-apps.html
    T[_l].update({'sy.p1_t': DOSSIER[_l]['sy.p3_t'], 'sy.p1_d': DOSSIER[_l]['sy.p3_d']})

AI = {
 'page': 'ai-automation.html', 'slug': 'ai', 'icon': 'AidedCAM.png', 'host': 'd_ai', 'result': 'd_result',
 'use': [(None, 'u1'), (None, 'u2'), (None, 'u3')], 'can': 0, 'faq': ['lic', 'data', 'cost', 'time', 'way'], 'sectors': SECTORS,
 'design': [('v1', 'video/ai-mandrel.mp4', 'video/ai-mandrel.webp'), ('v2', 'video/ai-pot-mould.mp4', 'video/ai-pot-mould.webp')],
 'poss': [('p1', 'video/sys-element-dossier.mp4', 'video/sys-element-dossier.webp')],
 'schema': {'name': 'AI integration for manufacturing and construction', 'serviceType': 'AI integration in custom CAD/CAM/BIM and business software',
            'description': 'AI built into software made for one company: 3D model design from a description, reading drawings, orders and reports, quote drafts and document search. AI proposes, fixed rules check and an engineer approves. The AI model can run on the company\'s own computers.'},
 'T': T}
