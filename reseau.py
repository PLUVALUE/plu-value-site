# -*- coding: utf-8 -*-
# Page privée d'inscription des partenaires du réseau (marchands, investisseurs, artisans).
# Les réponses partent vers la fonction Supabase « inscription » (table partenaires). Page non indexée, absente du menu et du sitemap.

CHARTE_VERSION = "partenaire-v1-2026-12"
API = "https://xkuiwbrtnrhyjbbktule.supabase.co/functions/v1/inscription"

TITLE = "Rejoindre le réseau PLU Value | Inscription des partenaires"
DESC = "Inscription des partenaires du réseau PLU Value : zone principale, compétences, engagement signé en ligne."
SLUG = "rejoindre-le-reseau"

BODY = """  <section aria-labelledby="h1">
    <span class="eyebrow">Réseau de partenaires · inscriptions ouvertes jusqu'au 31 décembre 2026</span>
    <h1 id="h1">Rejoindre le réseau PLU Value</h1>
    <p class="lead">Nous vous transmettons des adresses à potentiel dans votre zone, hors marché et sur le marché. Vous gérez les vendeurs et les agences, selon vos compétences. Cinq minutes : vos coordonnées, votre zone et vos étapes, puis l'engagement signé en ligne.</p>
  </section>
  <section aria-labelledby="h-f">
    <h2 id="h-f">Votre inscription</h2>
    <form id="reseau" novalidate>
      <p class="hidden-bot"><label>Ne pas remplir <input name="site_web" id="site_web" tabindex="-1" autocomplete="off"></label></p>

      <fieldset>
        <legend>Vous</legend>
        <div class="row two">
          <div class="f"><label for="r-nom">Nom et prénom *</label><input id="r-nom" name="nom" required autocomplete="name"></div>
          <div class="f"><label for="r-activite">Votre activité *</label>
            <select id="r-activite" name="activite" required>
              <option value="">Choisir…</option>
              <option>Marchand de biens</option><option>Investisseur</option><option>Agent immobilier</option>
              <option>Artisan, maître d'œuvre</option><option>Architecte, géomètre</option><option>Autre</option>
            </select></div>
        </div>
        <div class="row two">
          <div class="f"><label for="r-whatsapp">Numéro WhatsApp * <span class="hint">canal principal pour les adresses</span></label><input id="r-whatsapp" name="whatsapp" type="tel" required autocomplete="tel" placeholder="06 12 34 56 78"></div>
          <div class="f"><label for="r-email">E-mail * <span class="hint">pour les documents et le suivi</span></label><input id="r-email" name="email" type="email" required autocomplete="email"></div>
        </div>
        <div class="row two">
          <div class="f"><label for="r-societe">Société <span class="hint">si vous en avez une</span></label><input id="r-societe" name="societe"></div>
          <div class="f"><label for="r-siret">SIRET <span class="hint">facultatif</span></label><input id="r-siret" name="siret" class="mono" inputmode="numeric"></div>
        </div>
      </fieldset>

      <fieldset>
        <legend>Votre zone</legend>
        <p class="hint">Chacun a une zone principale de prospection. Les zones secondaires nous permettent de vous donner plus de travail si vous le souhaitez.</p>
        <div class="row two">
          <div class="f"><label for="r-zone">Zone principale : commune de référence *</label><input id="r-zone" name="zone_principale" required placeholder="Ex. Verrières-le-Buisson (91)"></div>
          <div class="f"><label for="r-rayon">Rayon autour *</label>
            <select id="r-rayon" name="rayon_km" required>
              <option value="">Choisir…</option><option value="5">5 km</option><option value="10">10 km</option><option value="15">15 km</option>
              <option value="20">20 km</option><option value="30">30 km</option><option value="50">50 km</option>
            </select></div>
        </div>
        <div class="f"><label for="r-zones2">Zones secondaires <span class="hint">communes ou départements, si vous voulez travailler davantage</span></label><textarea id="r-zones2" name="zones_secondaires" placeholder="Ex. sud 92, nord 91, Versailles"></textarea></div>
      </fieldset>

      <fieldset>
        <legend>Vos compétences</legend>
        <div class="f"><span>Les étapes que vous prenez en charge dans une opération</span>
          <div class="chips">
            <label><input type="checkbox" name="etapes" value="nego">Recherche et négociation avec vendeurs et agences</label>
            <label><input type="checkbox" name="etapes" value="visites">Visites</label>
            <label><input type="checkbox" name="etapes" value="intervenants">Gestion des intervenants (architecte, géomètre, mairie, devis)</label>
            <label><input type="checkbox" name="etapes" value="travaux">Gestion des travaux</label>
            <label><input type="checkbox" name="etapes" value="financement">Financement en propre</label>
            <label><input type="checkbox" name="etapes" value="signature">Signature de l'acte d'achat (je porte l'achat)</label>
          </div>
        </div>
        <div class="f"><span>Le type d'opérations qui vous intéresse</span>
          <div class="chips">
            <label><input type="radio" name="type_operations" value="valorisation">Contrat de valorisation (le vendeur signe avec PLU Value, sans achat)</label>
            <label><input type="radio" name="type_operations" value="marchand">Marchand de biens (j'achète)</label>
            <label><input type="radio" name="type_operations" value="les_deux" checked>Les deux, selon l'opération</label>
          </div>
        </div>
        <div class="row two">
          <div class="f"><label for="r-capacite">Biens suivis en parallèle</label>
            <select id="r-capacite" name="capacite"><option value="">Choisir…</option><option value="1-2">1 à 2</option><option value="3-5">3 à 5</option><option value="6+">6 ou plus</option></select></div>
          <div class="f"><label for="r-dispo">Disponibilités pour visites et appels</label><input id="r-dispo" name="disponibilites" placeholder="Ex. soirs et samedis"></div>
        </div>
        <div class="f"><label for="r-notes">Autre chose d'important <span class="hint">expérience, contraintes, ce que vous cherchez</span></label><textarea id="r-notes" name="notes"></textarea></div>
      </fieldset>

      <details class="charter" id="charte-texte">
        <summary>Engagement du partenaire (confidentialité, non-contournement, opérations)</summary>
        <div class="body">
          <p><strong>Entre</strong> l'équipe PLU Value, représentée par Yannis Amallah (« PLU Value »), <strong>et</strong> la personne qui s'inscrit sur cette page (« le Partenaire »). L'acceptation en ligne, avec le nom tapé, vaut signature de l'engagement.</p>
          <h4>Article 1. Objet</h4>
          <p>Le Partenaire rejoint le réseau PLU Value et reçoit des adresses de biens à potentiel dans sa zone. Chaque opération est précisée par une annexe écrite.</p>
          <h4>Article 2. Confidentialité</h4>
          <ol>
            <li>Les adresses, identités, prix et documents transmis par PLU Value sont confidentiels et ne servent qu'aux opérations convenues.</li>
            <li>Ils ne sont ni publiés, ni revendus, ni transmis à des tiers, hors professionnels nécessaires à l'opération (géomètre, architecte, notaire, avocat, financeur) tenus à une confidentialité équivalente.</li>
            <li>L'obligation dure pendant toute la relation et 24 mois après le dernier échange relatif au bien.</li>
          </ol>
          <h4>Article 3. Non-contournement</h4>
          <ol>
            <li>Pendant 24 mois à compter de la transmission d'un bien, le Partenaire s'interdit, en dehors du cadre convenu pour l'opération, de contacter le propriétaire, ses mandataires ou l'agence du bien, et de l'acquérir ou de le valoriser hors du réseau.</li>
            <li>PLU Value s'interdit de la même façon de contourner le Partenaire sur un bien qui lui est attribué.</li>
          </ol>
          <h4>Article 4. Zones</h4>
          <p>Une zone principale est attribuée au Partenaire après validation de son inscription. Des zones secondaires peuvent lui être confiées selon son activité. PLU Value peut ajuster les zones pour éviter les chevauchements.</p>
          <h4>Article 5. Opérations et rémunération</h4>
          <ol>
            <li>Un bien est traité en contrat de valorisation ou en marchand de biens, selon la situation.</li>
            <li>Pour chaque opération, une annexe écrite fixe, avant tout engagement, les étapes confiées au Partenaire, la répartition de la valeur et les risques pris par chacun. Aucune rémunération n'est due en dehors de l'annexe.</li>
            <li>L'inscription est gratuite : aucune somme n'est due à PLU Value pour rejoindre le réseau.</li>
          </ol>
          <h4>Article 6. Engagements du Partenaire</h4>
          <ol>
            <li>Respecter les règles légales de son activité.</li>
            <li>Donner un retour sur chaque bien transmis (intéressé, visité, offre, abandonné), dans les cinq jours.</li>
            <li>Ne communiquer, au nom de PLU Value, ni prix ni offre sans son accord écrit.</li>
          </ol>
          <h4>Article 7. Données personnelles</h4>
          <p>Les données de cette inscription servent uniquement au fonctionnement du réseau. Chacun peut demander l'accès, la rectification ou la suppression de ses données à contact@plu-value.fr.</p>
          <h4>Article 8. Droit applicable</h4>
          <p>L'engagement est soumis au droit français. En cas de différend, les parties cherchent d'abord une solution amiable ; à défaut, les tribunaux du ressort de Créteil sont compétents.</p>
        </div>
      </details>

      <fieldset>
        <legend>Signature</legend>
        <div class="f"><label for="r-signature">Nom et prénom, tapés en toutes lettres *</label><input id="r-signature" name="signature_nom" required autocomplete="name"></div>
        <div class="consent">
          <label><input type="checkbox" id="r-charte" required><span>J'ai lu et j'accepte l'<a href="#charte-texte">engagement du partenaire</a> (version de décembre 2026). Mon nom tapé et la date d'envoi valent signature. *</span></label>
          <label><input type="checkbox" id="r-rgpd" required><span>J'accepte que mes informations soient utilisées pour le fonctionnement du réseau. *</span></label>
        </div>
      </fieldset>

      <div class="submit">
        <button class="btn primary" type="submit" id="r-send">Valider mon inscription</button>
        <span class="error" id="r-err" role="alert" hidden></span>
      </div>
    </form>

    <div class="receipt" id="r-receipt" tabindex="-1" hidden>
      <span class="eyebrow" style="color:var(--ok)">Inscription enregistrée</span>
      <h3>Merci, vous faites partie du réseau.</h3>
      <p>Référence <span class="ref mono" id="r-ref"></span> · signée le <span class="mono" id="r-date"></span></p>
      <p>Nicolas Kuhn, qui anime le réseau, valide votre zone principale et vous contacte sur WhatsApp. Vous recevez ensuite des adresses dans votre zone. Gardez votre référence.</p>
    </div>
  </section>
  <section aria-labelledby="h-c">
    <h2 id="h-c">Une question ?</h2>
    <div class="cta"><a class="btn ghost" href="https://wa.me/33756986700">WhatsApp</a><a class="btn ghost" href="mailto:contact@plu-value.fr">contact@plu-value.fr</a></div>
  </section>"""

SCRIPT = """<script>
(function(){
  var API=""" + repr(API).replace("'", '"') + """, VERSION=""" + repr(CHARTE_VERSION).replace("'", '"') + """;
  var form=document.getElementById('reseau'),err=document.getElementById('r-err'),btn=document.getElementById('r-send'),rec=document.getElementById('r-receipt');
  document.querySelectorAll('a[href="#charte-texte"]').forEach(function(a){a.addEventListener('click',function(){document.getElementById('charte-texte').open=true})});
  function fail(m,el){err.textContent=m;err.hidden=false;if(el){el.focus()}}
  form.addEventListener('submit',async function(e){
    e.preventDefault();err.hidden=true;
    var v=function(id){return document.getElementById(id).value.trim()};
    var checks=[['r-nom','Indiquez votre nom et prénom.'],['r-activite','Choisissez votre activité.'],['r-whatsapp','Indiquez votre numéro WhatsApp.'],['r-email','Indiquez votre e-mail.'],['r-zone','Indiquez votre zone principale.'],['r-rayon','Choisissez un rayon.'],['r-signature','Tapez votre nom complet pour signer.']];
    for(var i=0;i<checks.length;i++){if(!v(checks[i][0]))return fail(checks[i][1],document.getElementById(checks[i][0]))}
    if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v('r-email')))return fail('Adresse e-mail invalide.',document.getElementById('r-email'));
    if(v('r-whatsapp').replace(/\\D/g,'').length<9)return fail('Numéro WhatsApp invalide.',document.getElementById('r-whatsapp'));
    if(!document.getElementById('r-charte').checked||!document.getElementById('r-rgpd').checked)return fail('Cochez l’engagement et l’accord sur vos données.');
    var etapes=[].slice.call(form.querySelectorAll('input[name=etapes]:checked')).map(function(x){return x.value});
    var typ=form.querySelector('input[name=type_operations]:checked');
    var body={nom:v('r-nom'),activite:v('r-activite'),whatsapp:v('r-whatsapp'),email:v('r-email'),societe:v('r-societe'),siret:v('r-siret'),
      zone_principale:v('r-zone'),rayon_km:Number(v('r-rayon')),zones_secondaires:v('r-zones2'),etapes:etapes,type_operations:typ?typ.value:'',
      capacite:v('r-capacite'),disponibilites:v('r-dispo'),notes:v('r-notes'),charte_version:VERSION,charte_acceptee:true,rgpd:true,
      signature_nom:v('r-signature'),site_web:document.getElementById('site_web').value};
    btn.disabled=true;btn.textContent='Envoi…';
    try{
      var r=await fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
      var d=await r.json();
      if(!d.ok)throw new Error(d.error||'erreur');
      document.getElementById('r-ref').textContent=d.reference;
      document.getElementById('r-date').textContent=new Date(d.date||Date.now()).toLocaleString('fr-FR',{dateStyle:'long',timeStyle:'short'});
      form.hidden=true;rec.hidden=false;rec.focus();
    }catch(x){fail((x&&x.message&&x.message!=='erreur'&&x.message!=='Failed to fetch')?x.message:'L’envoi n’a pas abouti. Réessayez, ou écrivez-nous à contact@plu-value.fr.')}
    finally{btn.disabled=false;btn.textContent='Valider mon inscription'}
  });
})();
</script>"""
