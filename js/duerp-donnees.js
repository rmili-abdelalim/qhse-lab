// Données fictives de l’atelier DUERP. [libellé, phrase de risque, personnes exposées, premier réflexe]
export const UNITES = {
 "Accueil et poste de sécurité": [
  [
   "Agent seul la nuit",
   "Absence de secours pour l’agent seul la nuit en cas de malaise ou d’agression",
   "Agents de sécurité"
  ],
  [
   "Agressions verbales",
   "Agression verbale ou physique à l’accueil lors d’un refus d’accès",
   "Personnel d’accueil et de sécurité"
  ],
  [
   "Écrans de surveillance",
   "Fatigue visuelle et posture prolongée devant les écrans de surveillance",
   "Agents de sécurité"
  ]
 ],
 "Bureaux et espace ouvert": [
  [
   "Écran et reflets",
   "Fatigue visuelle et douleurs par écran mal placé et reflets",
   "Personnel administratif"
  ],
  [
   "Câbles au sol",
   "Chute de plain-pied sur des câbles dans un passage",
   "Tous les occupants"
  ],
  [
   "Charge de travail",
   "Tensions et erreurs liées aux interruptions et délais en espace ouvert",
   "Personnel administratif"
  ]
 ],
 "Parking et livraisons": [
  [
   "Rampe partagée",
   "Heurt d’un piéton par un véhicule sur la rampe",
   "Salariés, agents en ronde"
  ],
  [
   "Cartons à porter",
   "Douleurs et blessures lors du port répété de cartons à la livraison",
   "Accueil, services généraux"
  ]
 ],
 "Locaux techniques": [
  [
   "Eau près d’un tableau",
   "Électrisation près d’un tableau électrique avec eau au sol",
   "Technicien, agents en ronde"
  ],
  [
   "Accès encombré",
   "Chute ou évacuation gênée par du matériel stocké dans le local",
   "Technicien, agents"
  ]
 ],
 "Toiture et ventilation": [
  [
   "Accès sans protection",
   "Chute de hauteur lors de l’accès à la ventilation en toiture",
   "Technicien, prestataires"
  ],
  [
   "Chaleur en été",
   "Malaise lors d’une intervention en plein soleil",
   "Technicien"
  ]
 ],
 "Entretien et déchets": [
  [
   "Produit transvasé",
   "Brûlure ou intoxication par un produit transvasé sans étiquette",
   "Personnel d’entretien"
  ],
  [
   "Sol mouillé",
   "Chute sur sol mouillé pendant le nettoyage en présence des occupants",
   "Entretien et occupants"
  ]
 ],
 "Sécurité de nuit et rondes": [
  [
   "Sous-sol sans réseau",
   "Impossibilité d’alerter au sous-sol lors d’une ronde",
   "Agents de nuit"
  ],
  [
   "Escalier mal éclairé",
   "Chute dans un escalier mal éclairé pendant la ronde",
   "Agents de nuit"
  ],
  [
   "Horaires de nuit",
   "Fatigue et baisse de vigilance liées au travail de nuit",
   "Agents de nuit"
  ]
 ],
 "Sécurité incendie et évacuation": [
  [
   "Défaut du SSI",
   "Détection ou alarme incendie tardive à cause d’un défaut du système de sécurité incendie",
   "Occupants, public, agents de sécurité",
   "Identifie la zone touchée, alerte le responsable, organise la surveillance de la zone, fais dépanner et trace au registre de sécurité."
  ],
  [
   "Porte coupe-feu bloquée",
   "Propagation rapide des fumées par une porte coupe-feu maintenue ouverte",
   "Occupants, public",
   "Retire la cale tout de suite et vérifie que la porte se ferme."
  ],
  [
   "Dégagement encombré",
   "Évacuation ralentie ou bloquée par du stockage dans un dégagement",
   "Occupants, public",
   "Dégage tout de suite, puis traite la cause du stockage."
  ],
  [
   "Désenfumage indisponible",
   "Enfumage des circulations en cas d’incendie par indisponibilité du désenfumage",
   "Occupants, public, secours",
   "Signale, écris des mesures compensatoires et fais dépanner avec une date."
  ],
  [
   "Coactivité pendant des travaux",
   "Départ de feu lors de travaux par point chaud avec détection neutralisée",
   "Occupants, entreprises extérieures",
   "Plan de prévention, permis de feu, surveillance après travaux et remise en service vérifiée de la détection."
  ]
 ]
};
export const EXEMPLE = [
 {
  "unite": "Sécurité de nuit et rondes",
  "risque": "Impossibilité d’alerter au sous-sol lors d’une ronde",
  "personnes": "Agents de nuit",
  "g": 4,
  "f": 4,
  "justif": "Aucun réseau au niveau -2, ronde chaque nuit",
  "existant": "",
  "maitrise": "faible",
  "mesure": "Radio immédiatement, puis alarme pour travailleur isolé",
  "conditions": "Essais sur tout le parcours",
  "resp": "Responsable sécurité",
  "echeance": "2027-01-31",
  "cout": 2400,
  "indicateur": "Alerte reçue en tout point du parcours",
  "immediat": true
 },
 {
  "unite": "Toiture et ventilation",
  "risque": "Chute de hauteur lors de l’accès à la ventilation en toiture",
  "personnes": "Technicien, prestataires",
  "g": 4,
  "f": 2,
  "justif": "Accès mensuel sans garde-corps",
  "existant": "",
  "maitrise": "faible",
  "mesure": "Accès interdit sans protection, puis garde-corps",
  "conditions": "Entreprise qualifiée, plan de prévention",
  "resp": "Directeur technique",
  "echeance": "2027-03-31",
  "cout": 6800,
  "indicateur": "Accès protégés et vérifiés",
  "immediat": false
 },
 {
  "unite": "Bureaux et espace ouvert",
  "risque": "Fatigue visuelle et douleurs par écran mal placé et reflets",
  "personnes": "Personnel administratif",
  "g": 1,
  "f": 4,
  "justif": "Plaintes chaque jour côté fenêtres",
  "existant": "",
  "maitrise": "faible",
  "mesure": "Stores et repositionnement des postes",
  "conditions": "Choix avec les occupants",
  "resp": "Services généraux",
  "echeance": "2027-06-30",
  "cout": 1900,
  "indicateur": "Reflets disparus à l’observation",
  "immediat": false
 }
];
