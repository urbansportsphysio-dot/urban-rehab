"""Stylised knee scans drawn in SVG (no stock images): X-ray AP view and MRI sagittal view, 300x380 viewBox.
Element ids (prefixed) let the timeline highlight the ACL, the tear, the menisci and the bones."""


def xray(p="x"):
    return f"""<svg viewBox="0 0 300 380" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
  <defs>
    <radialGradient id="{p}bg" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#16202B"/><stop offset="1" stop-color="#03060A"/></radialGradient>
    <linearGradient id="{p}bone" x1="0" x2="1"><stop offset="0" stop-color="#F4FAFF" stop-opacity="0.95"/><stop offset="0.25" stop-color="#C9D6E0" stop-opacity="0.72"/>
      <stop offset="0.5" stop-color="#AFC0CC" stop-opacity="0.6"/><stop offset="0.75" stop-color="#C9D6E0" stop-opacity="0.72"/><stop offset="1" stop-color="#F4FAFF" stop-opacity="0.95"/></linearGradient>
    <filter id="{p}glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <filter id="{p}soft"><feGaussianBlur stdDeviation="9"/></filter>
  </defs>
  <rect width="300" height="380" fill="url(#{p}bg)"/>
  <path d="M62,0 L238,0 C240,90 262,150 258,200 C255,250 232,300 226,380 L74,380 C68,300 45,250 42,200 C38,150 60,90 62,0 Z" fill="#7F96A8" opacity="0.16" filter="url(#{p}soft)"/>
  <g filter="url(#{p}glow)" stroke="#FFFFFF" stroke-opacity="0.85" stroke-width="2.4">
    <path id="{p}fem" d="M113,0 L111,92 C108,122 80,140 72,170 C66,193 80,206 101,206 C119,206 133,197 142,189 C146,185 154,185 158,189 C167,197 181,206 199,206 C220,206 234,193 228,170 C220,140 192,122 189,92 L187,0 Z" fill="url(#{p}bone)"/>
    <path id="{p}tib" d="M72,223 C70,215 80,213 100,214 C120,215 135,217 143,211 L150,200 L157,211 C165,217 180,215 200,214 C220,213 232,215 230,223 C228,246 205,263 188,281 L182,380 L122,380 L114,281 C96,263 74,246 72,223 Z" fill="url(#{p}bone)"/>
    <path id="{p}fib" d="M214,259 C214,247 236,245 240,257 C243,269 236,277 234,285 L232,380 L222,380 L222,287 C216,279 214,269 214,259 Z" fill="url(#{p}bone)" stroke-width="1.8"/>
  </g>
  <ellipse cx="150" cy="160" rx="33" ry="40" fill="#FFFFFF" fill-opacity="0.14" stroke="#FFFFFF" stroke-opacity="0.3" stroke-width="1.5"/>
  <path d="M120,70 L118,140 M180,70 L182,140 M130,300 L132,370 M172,300 L170,370" stroke="#FFFFFF" stroke-opacity="0.12" stroke-width="7" fill="none"/>
  <text data-layout-ignore x="18" y="34" font-family="Space Mono, monospace" font-size="20" font-weight="700" fill="#EAF6FF" opacity="0.8">R</text>
</svg>"""


def mri(p="m"):
    return f"""<svg viewBox="0 0 300 380" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
  <defs>
    <radialGradient id="{p}marrow" cx="45%" cy="40%" r="70%"><stop offset="0" stop-color="#C7CACD"/><stop offset="1" stop-color="#8E9397"/></radialGradient>
    <linearGradient id="{p}fat" x1="0" x2="1"><stop offset="0" stop-color="#6E7378"/><stop offset="0.2" stop-color="#3B4044"/><stop offset="0.8" stop-color="#3B4044"/><stop offset="1" stop-color="#7A7F84"/></linearGradient>
    <filter id="{p}s"><feGaussianBlur stdDeviation="1.1"/></filter>
    <filter id="{p}g" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <pattern id="{p}scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" opacity="0.18"/></pattern>
  </defs>
  <rect width="300" height="380" fill="#040506"/>
  <g filter="url(#{p}s)">
    <path d="M58,0 L250,0 C252,70 262,120 262,170 C262,215 250,255 240,300 L232,380 L76,380 C70,320 50,260 48,200 C46,130 56,70 58,0 Z" fill="url(#{p}fat)"/>
    <path d="M196,0 C198,60 206,110 210,140" stroke="#121417" stroke-width="12" fill="none" stroke-linecap="round"/>
    <path d="M186,218 C196,236 200,252 200,268 C190,262 178,250 172,236 Z" fill="#9EA3A8"/>
    <path id="{p}fem" d="M118,0 L116,100 C104,128 68,150 68,188 C68,222 102,236 140,234 C176,232 194,212 192,186 C190,166 180,146 178,120 L178,0 Z" fill="url(#{p}marrow)" stroke="#16181B" stroke-width="5"/>
    <path id="{p}pat" d="M198,138 C212,134 226,150 226,172 C226,192 216,206 204,204 C194,202 190,186 191,168 C192,152 192,140 198,138 Z" fill="url(#{p}marrow)" stroke="#16181B" stroke-width="4"/>
    <path d="M210,205 C212,232 210,258 206,284" stroke="#111316" stroke-width="10" fill="none" stroke-linecap="round"/>
    <path id="{p}tib" d="M92,252 C90,244 110,242 150,243 C185,244 206,246 206,254 C206,268 200,282 196,298 L188,380 L118,380 L112,298 C104,282 94,268 92,252 Z" fill="url(#{p}marrow)" stroke="#16181B" stroke-width="5"/>
    <path id="{p}men1" d="M92,236 L128,240 L96,250 Z" fill="#111316"/>
    <path id="{p}men2" d="M172,240 L204,236 L202,250 Z" fill="#111316"/>
    <path d="M156,214 C146,230 128,242 112,254" stroke="#2A2E33" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path id="{p}acl" d="M126,198 L168,246" stroke="#0E1012" stroke-width="10" fill="none" stroke-linecap="round"/>
  </g>
  <path id="{p}aclhi" d="M126,198 L168,246" stroke="#39F3D0" stroke-width="8" fill="none" stroke-linecap="round" filter="url(#{p}g)" opacity="0"/>
  <g id="{p}tear" opacity="0" filter="url(#{p}g)">
    <path d="M126,198 L143,217 L139,222 L146,220" stroke="#FF5C6C" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M168,246 L153,229 L157,225 L150,227" stroke="#FF5C6C" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <g id="{p}menhi" opacity="0" filter="url(#{p}g)">
    <path d="M92,236 L128,240 L96,250 Z" fill="none" stroke="#FFB547" stroke-width="3.5"/>
    <path d="M172,240 L204,236 L202,250 Z" fill="none" stroke="#FFB547" stroke-width="3.5"/>
  </g>
  <rect width="300" height="380" fill="url(#{p}scan)"/>
</svg>"""
