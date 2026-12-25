# Almendra.info — plan de construction (préparé le 23/12/2026)

Document de référence complet (audit + architecture) : https://claude.ai/artifact/K7k22faKyn2agtJbwX5n2u

## Socle
- GitHub (dépôt almendra-info) → Cloudflare Pages. Générateur Astro 7 (installé ici), Markdown/HTML.
- URL : www.almendra.info canonique ; sortie en fichiers `/AAAA/MM/slug.html` (build.format "file").
- Formulaires : Pages Functions + Cloudflare Email Service (adresse vérifiée) + Turnstile.
- Stats : Cloudflare Web Analytics ; compteur public optionnel (Function + KV/D1).
- Recherche : Pagefind. RSS (/rss.xml) + sitemap auto. JSON-LD Article, BreadcrumbList, Organization, WebSite.
- Redirections : `public/_redirects` (3 slugs corrigés, libellés Blogger → rubriques, anciens flux).

## Ligne éditoriale
Média d'information d'abord (quasi-totalité du contenu). Appels commerciaux visibles mais à emplacements fixes
(bandeau d'accueil, menu, encadré fin d'article, pied de page). Andanuts nommé uniquement sur la page Productores
et dans la confirmation d'envoi ; lien discret « Un proyecto de Med Adel » → https://andanuts.com (pied de page + page auteur).

## Contenus existants (content/manifest.json)
14 articles inventoriés (13 en ligne + F11 programmé 24/12 00:22). 9 convertis dans content/posts/.
Manquent les textes de : V001 cosecha 2026/27, F04 grano/cáscara, V003 boletín s49, F07 ecológica, F06 quién es quién
→ à récupérer via l'export Blogger (Paramètres > Gérer le blog > Sauvegarder le contenu, fichier .xml).
Brouillon non publié : content/drafts/V014_boletin_s50.html (écarté).

## Rubriques (8)
mercado-y-precios · boletin-semanal · produccion-y-cosecha · variedades · calidad-y-normas · comercio-exterior ·
almendra-ecologica · sector-y-guias

## Pages à rédiger (espagnol)
### Accueil (Inicio)
Présentation courte (qui, quoi, sources officielles) → dernières publications → dernier boletín → 3 pages piliers →
rubriques → bandeau « ¿Produce o comercializa almendra? » → bandeau « ¿Busca almendra española? » (à confirmer).
### Actualidad
Liste de toutes les publications, filtre par rubrique, pagination, lien RSS/newsletter.
### Pages piliers
1. /almendra-espanola/ — La almendra española : spécificités (secano, variétés autochtones, bio), chiffres clés
   (MAPA), formes commerciales (cáscara, grano, calibres), saisonnalité, s'approvisionner ; liens vers toutes rubriques.
2. /produccion-almendra-espana/ — Producción : surfaces/récoltes par campagne (MAPA), par CCAA, regadío/secano,
   calendrier ; s'appuie sur V001, F05, F09, F04.
3. /variedades-almendra-espanola-americana/ — fiches variétés ES (Marcona, Largueta, Comuna, Guara, Soleta, Belona,
   Lauranne, Vairo, Penta…) + tableau d'équivalences avec variétés/catégories US (Nonpareil, Carmel, Independence,
   California type…) par forme, calibre, saveur, usage, prix ; chaque équivalence sourcée ; Marcona = sans équivalent.
   S'appuie sur F01, F08, F11.
### Pages
- Sobre Almendra.info (mission, méthode, sources, indépendance éditoriale)
- Autor: Med Adel (18 ans de négoce international de fruits secs ; lien discret andanuts.com)
- Contacto (formulaire général)
- Productores y proveedores — « ¿Produce o comercializa almendra? Colabore con nosotros » : formulaire d'offre
  (nombre, empresa, tipo de actor, provincia, variedad, cáscara/grano, calibre, convencional/ecológico, volumen,
  plazo, precio orientativo, mensaje, adjunto, RGPD) ; phrase sobre : propuestas estudiadas con Andanuts.
- ¿Busca almendra española? (à confirmer) — demande d'offre acheteurs (producto, variedad, calibre, volumen, destino, incoterm).
- Colaboraciones y publicidad (formats : artículo patrocinado, enlace partner, destacado ; formulaire)
- Glosario (F13), Archivo, Buscador
- Légal : Aviso legal (titulaire à confirmer), Privacidad, Cookies, Transparencia de afiliación
### Formats éditoriaux récurrents
Boletín semanal · actualité/flashes · guides · pages piliers mises à jour par campagne · glossaire/FAQ ·
1 sujet grand public/semaine (nutrition, turrón, floraison, histoire). Version EN des piliers ensuite (/en/, hreflang).

## Photos (licence commerciale OK, crédit obligatoire)
- Fleur d'amandier, Canteras (Cartagena) — Retama — CC BY-SA 3.0 — https://api.eol.org/media/29138170
- Amandier, Pozoamargo (Albacete) — Tamorlan — CC BY 3.0 — https://api.eol.org/media/29138227
- Réserve : « Los almendros en primavera » — Pinedopaul — domaine public, lieu non précisé
- À vérifier : Tuéjar (Valencia), Álora (Málaga) sur Commons. Exclue : Procomún Granada (CC BY-NC).
Téléchargement par Med Adel (l'espace de travail ne peut pas récupérer les images).

## Questions ouvertes (à poser une par une, au moment voulu)
Titulaire du site (mentions légales LSSI / RGPD) · adresse(s) de réception des formulaires · compteur public ou privé ·
format d'URL des nouveaux articles · logo · sort de l'ancien Blogger · page acheteurs oui/non · version EN quand.
