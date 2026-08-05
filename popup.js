document.addEventListener('DOMContentLoaded', () => {
  const briefText = document.getElementById('brief-text');
  const btnAnalyze = document.getElementById('btn-analyze');
  const btnPaste = document.getElementById('btn-paste');
  const resultsCard = document.getElementById('results-card');
  const riskBadge = document.getElementById('risk-badge');
  const scoreText = document.getElementById('score-text');
  const findingsList = document.getElementById('findings-list');
  const btnCopyRuge = document.getElementById('btn-copy-ruge');

  btnPaste.addEventListener('click', async () => {
    try {
      const text = await navigator.clipboard.readText();
      briefText.value = text;
    } catch (e) {
      alert('Bitte fügen Sie den Text manuell über Strg+V ein.');
    }
  });

  btnAnalyze.addEventListener('click', () => {
    const content = briefText.value.trim();
    if (!content) {
      alert('Bitte geben Sie einen Text zur Prüfung ein.');
      return;
    }

    analyzeBrief(content);
  });

  function analyzeBrief(text) {
    const findings = [];
    let score = 100;

    const lower = text.toLowerCase();

    // 1. Zitiergebot Check (Art. 19 Abs. 1 S. 2 GG)
    const hasZitiergebot = lower.includes('art. 19') || lower.includes('artikel 19') || lower.includes('zitiergebot');
    const hasGrundrechtseingriff = lower.includes('inobhutnahme') || lower.includes('sanktion') || lower.includes('einschränkung') || lower.includes('anordnung') || lower.includes('durchsuchung');

    if (hasGrundrechtseingriff && !hasZitiergebot) {
      score -= 40;
      findings.push({
        type: 'danger',
        title: '⚠️ ZITIERGEBOT INFRAGAGESTELLT (Art. 19 Abs. 1 S. 2 GG)',
        detail: 'Der Schriftsatz ordnet grundrechtseinschränkende Maßnahmen an, nennt aber das verfassungsrechtliche Zitiergebot nach Art. 19 GG nicht. Die Norm ist nach BVerfG 1 BvR 668/04 nichtig.'
      });
    }

    // 2. ERV Elektronischer Rechtsverkehr Check
    const isPapiererwaehnung = lower.includes('postzustellung') || lower.includes('brief') || lower.includes('zugestellt am') || lower.includes('papier');
    const hasErvCitation = lower.includes('130a zpo') || lower.includes('55a vwgo') || lower.includes('65a sgg') || lower.includes('erv');

    if (isPapiererwaehnung && !hasErvCitation) {
      score -= 30;
      findings.push({
        type: 'danger',
        title: '🚨 VERSTOß GEGEN ELEKTRONISCHEN RECHTSVERKEHR (ERV)',
        detail: 'Zustellung in Papierform festgestellt. Behörden/Gerichte unterliegen seit 2022 der aktiven Nutzungspflicht des ERV. Formeller Übermittlungsmangel.'
      });
    }

    // 3. Gehörsverstoß / Paternalismus
    if (lower.includes('unerreichbar') || lower.includes('ohne anhörung') || lower.includes('ohne mündliche verhandlung')) {
      score -= 20;
      findings.push({
        type: 'danger',
        title: '🛑 MÖGLICHER GEHÖRSVERSTOß (Art. 103 GG)',
        detail: 'Verfahrensausschluss oder Entscheidung ohne Anhörung entdeckt. Verstoß gegen das Gebot des rechtlichen Gehörs.'
      });
    }

    if (findings.length === 0) {
      findings.push({
        type: 'success',
        title: '✅ Keine offensichtlichen Formfehler erkannt',
        detail: 'Das Dokument enthält grundlegende Verweise. Empfehlung: Vollständige Normenkontrolle auf Menschenrechtverteidiger.com durchführen.'
      });
    }

    // Render results
    resultsCard.classList.remove('hidden');
    scoreText.textContent = `Formmangel-Index: ${100 - score}%`;

    if (score < 70) {
      riskBadge.className = 'badge badge-danger';
      riskBadge.textContent = 'ERHEBLICHE FORMMÄNGEL';
    } else {
      riskBadge.className = 'badge badge-success';
      riskBadge.textContent = 'FORMAL UNBEDENKLICH';
    }

    findingsList.innerHTML = findings.map(f => `
      <div class="finding-item ${f.type}">
        <strong>${f.title}</strong>
        <p>${f.detail}</p>
      </div>
    `).join('');
  }

  btnCopyRuge.addEventListener('click', () => {
    const rugeText = `### FORMELLE RÜGE: Verstoß gegen Art. 19 GG (Zitiergebot) & ERV-Nutzungspflicht

Es wird formell gerügt, dass das zugestellte Schreiben/der Beschluss vom [Datum] gegen das verfassungsrechtliche Zitiergebot nach Art. 19 Abs. 1 Satz 2 GG verstößt. Fehlt die ausdrückliche Zitierung des eingeschränkten Grundrechts, ist die Maßnahme absolut nichtig (BVerfG 1 BvR 668/04).

Zudem wird gerügt, dass die Übermittlung in Papierform erfolgte, obwohl die zustellende Stelle gesetzlich verpflichtet ist, den elektronischen Rechtsverkehr (ERV) aktiv zu nutzen (§ 130a ZPO, § 55a VwGO, § 65a SGG). Einer Heilung dieses Zustellungsmangels wird hiermit ausdrücklich widersprochen.

Erstellt über den Verfassungs-Prüfer von https://menschenrechtverteidiger.com`;

    navigator.clipboard.writeText(rugeText).then(() => {
      alert('Formelle Rüge erfolgreich in die Zwischenablage kopiert!');
    });
  });
});
