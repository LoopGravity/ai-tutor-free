"""Writes the two Research Frontier illustrations (deterministic)."""
from pathlib import Path
def write(root):
    img = Path(root) / "assets/img"
    hero = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 180" role="img" aria-label="research illustration">\n'
      '<defs><linearGradient id="grf" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fbbf24"/><stop offset="1" stop-color="#34d399"/></linearGradient>'
      '<radialGradient id="rrf" cx=".3" cy=".2" r=".9"><stop stop-color="#fbbf24" stop-opacity=".22"/><stop offset="1" stop-color="#34d399" stop-opacity="0"/></radialGradient></defs>\n'
      '<rect width="480" height="180" rx="14" fill="#0b1220"/><rect width="480" height="180" rx="14" fill="url(#rrf)"/>\n'
      '<g fill="#0e1520" stroke="url(#grf)" stroke-width="2"><rect x="70" y="40" width="110" height="100" rx="6"/><rect x="95" y="28" width="110" height="100" rx="6"/><rect x="120" y="16" width="110" height="100" rx="6"/></g>\n'
      '<g stroke="#64748b" stroke-width="3" stroke-linecap="round"><path d="M138 40h72M138 56h60M138 72h66M138 88h40"/></g>\n'
      '<g fill="none" stroke="url(#grf)" stroke-width="5" stroke-linecap="round"><circle cx="300" cy="82" r="38"/><path d="M328 110l40 40"/></g>\n'
      '<path d="M282 82l12 12 22-26" fill="none" stroke="#34d399" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>\n'
      '</svg>\n')
    lvl = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 140 80" role="img" aria-label="Level 1 DAIR.AI roundup"><defs><linearGradient id="grf1" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fbbf24"/><stop offset="1" stop-color="#34d399"/></linearGradient></defs>'
      '<rect x="30" y="18" width="40" height="46" rx="4" fill="#0e1520" stroke="url(#grf1)" stroke-width="2"/><path d="M38 30h24M38 38h20M38 46h22" stroke="#64748b" stroke-width="3" stroke-linecap="round"/>'
      '<circle cx="92" cy="40" r="16" fill="none" stroke="url(#grf1)" stroke-width="3"/><path d="M104 52l14 14" stroke="url(#grf1)" stroke-width="4" stroke-linecap="round"/></svg>\n')
    (img / "hero-research.svg").write_text(hero); (img / "level-research-1.svg").write_text(lvl)
