# -*- coding: utf-8 -*-
import json
import os
import shutil

OUTPUT_DIR = r"D:\botwebsite"

with open(os.path.join(OUTPUT_DIR, "catalog.json"), "r", encoding="utf-8") as f:
    catalog_json = f.read()

html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="referrer" content="no-referrer">
    <title>CineVibe — Your World of Cinema | 4K Movies, K-Drama & Anime Discovery</title>
    <link rel="manifest" href="/manifest.json">
    <meta name="theme-color" content="#E50914">
    <meta name="description" content="CineVibe Netflix Edition: Stream & Download 4K UHD Movies, Web Series, K-Dramas & Anime in Multi-Audio with Subtitles (144p to 4K).">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Cinzel:wght@700;800&display=swap" rel="stylesheet">
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">

    <script>
        tailwind.config = {{
            theme: {{
                extend: {{
                    colors: {{
                        brand: {{
                            black: '#141414',
                            dark: '#0B0B0B',
                            card: '#181818',
                            gold: '#E50914',
                            goldDark: '#B20710',
                            muted: '#B3B3B3'
                        }}
                    }},
                    fontFamily: {{
                        sans: ['"Plus Jakarta Sans"', 'sans-serif'],
                        cinematic: ['"Bebas Neue"', '"Plus Jakarta Sans"', 'sans-serif'],
                        display: ['"Bebas Neue"', 'sans-serif']
                    }}
                }}
            }}
        }}
    </script>

    <style>
        :root {{
            --cv-bg: #141414;
            --cv-accent: #E50914;
        }}
        html {{
            -webkit-overflow-scrolling: touch;
        }}
        body.theme-oled {{ --cv-bg: #000000; --cv-accent: #E50914; }}
        body.theme-midnight {{ --cv-bg: #060b16; --cv-accent: #38BDF8; }}
        body.theme-gold {{ --cv-bg: #080808; --cv-accent: #FFC928; }}
        body {{
            background-color: var(--cv-bg);
            color: #FFFFFF;
            font-family: 'Plus Jakarta Sans', sans-serif;
            overflow-x: hidden;
        }}
        .no-scrollbar::-webkit-scrollbar {{
            display: none;
        }}
        .no-scrollbar {{
            -ms-overflow-style: none;
            scrollbar-width: none;
        }}
        /* Lightweight opaque fallback by default (zero GPU blur cost on mobile/low-end) */
        .glass-panel {{
            background: rgba(20, 20, 20, 0.96);
        }}
        @media (min-width: 1024px) {{
            .glass-panel {{
                background: rgba(20, 20, 20, 0.88);
                backdrop-filter: blur(8px);
                -webkit-backdrop-filter: blur(8px);
            }}
        }}
        .card-surface {{
            background-color: #181818;
        }}
        .gold-glow {{
            box-shadow: 0 4px 20px rgba(229, 9, 20, 0.35);
        }}
        .netflix-logo {{
            font-family: 'Bebas Neue', sans-serif;
            color: #E50914;
            letter-spacing: 0.08em;
            text-shadow: 0 2px 10px rgba(229, 9, 20, 0.25);
        }}
        .top10-rank-svg {{
            font-family: 'Bebas Neue', sans-serif;
            font-size: 135px;
            font-weight: 900;
            fill: #141414;
            stroke: #595959;
            stroke-width: 4px;
            paint-order: stroke;
            line-height: 1;
            user-select: none;
        }}
        .shelf-row {{
            content-visibility: auto;
            contain-intrinsic-size: auto 340px;
        }}
        .shelf-track {{
            overscroll-behavior-x: contain;
            -webkit-overflow-scrolling: touch;
        }}
        .movie-card {{
            contain: layout style paint;
            transition: transform 0.16s ease-out;
        }}
        #catalogGrid > .movie-card {{
            content-visibility: auto;
            contain-intrinsic-size: 200px 330px;
        }}
        @media (hover: hover) and (pointer: fine) {{
            .movie-card:hover {{
                transform: translateY(-4px) scale(1.02);
                border-color: rgba(229, 9, 20, 0.55);
            }}
        }}
        body.lite-mode *, body.lite-mode *::before, body.lite-mode *::after {{
            animation: none !important;
            transition-duration: 0s !important;
            backdrop-filter: none !important;
            -webkit-backdrop-filter: none !important;
        }}
        body.lite-mode .glass-panel {{
            background: #141414 !important;
        }}
        body.lite-mode .gold-glow {{
            box-shadow: none !important;
        }}
    </style>
</head>
<body class="selection:bg-brand-gold selection:text-black pb-16 lg:pb-0">

    <!-- Toast Notification with Optional Undo -->
    <div id="toast" class="fixed bottom-20 lg:bottom-6 right-4 sm:right-6 z-[70] transform translate-y-24 opacity-0 pointer-events-none transition-all duration-300 flex items-center gap-3 px-5 py-3 rounded-xl glass-panel border border-brand-gold/30 shadow-2xl max-w-sm">
        <i id="toastIcon" class="fa-solid fa-circle-check text-brand-gold text-lg shrink-0"></i>
        <span id="toastMsg" class="text-xs sm:text-sm font-medium text-white flex-1">Action successful</span>
        <button id="toastUndoBtn" onclick="runToastUndo()" class="hidden px-2 py-0.5 rounded bg-brand-gold text-white text-[11px] font-extrabold shrink-0">Undo</button>
    </div>

    <!-- Floating Scroll To Top -->
    <button id="scrollTopBtn" onclick="window.scrollTo({{top:0,behavior:'smooth'}})" title="Back to top"
            class="hidden fixed bottom-20 lg:bottom-6 left-4 sm:left-6 z-40 w-10 h-10 rounded-full bg-brand-gold text-white shadow-xl hover:scale-110 transition flex items-center justify-center font-bold">
        <i class="fa-solid fa-arrow-up text-sm"></i>
    </button>

    <!-- ========================================== -->
    <!-- SECTION 1: NETFLIX-STYLE CINEVIBE LANDING  -->
    <!-- ========================================== -->
    <div id="landingPage" class="relative min-h-screen flex flex-col justify-between overflow-hidden bg-black">
        <div class="absolute inset-0 bg-cover bg-center opacity-40" 
             style="background-image: url('https://images.weserv.nl/?url=image.tmdb.org/t/p/original/nb3xI8XI3w4pMVZ38VijbsyBqP4.jpg');">
        </div>
        <div class="absolute inset-0 bg-gradient-to-t from-[#141414] via-black/75 to-black/85"></div>
        <div class="absolute inset-0 bg-gradient-to-b from-black/80 via-transparent to-[#141414]"></div>

        <!-- Landing Navigation -->
        <header class="relative z-10 max-w-7xl mx-auto w-full px-6 py-5 flex items-center justify-between">
            <div class="flex items-center gap-2.5 cursor-pointer" onclick="enterMainPlatform()">
                <div class="w-8 h-8 rounded bg-[#E50914] flex items-center justify-center font-display text-2xl font-black text-white shadow-lg">N</div>
                <span class="netflix-logo text-3xl sm:text-4xl font-black">CINEVIBE</span>
            </div>
            <div class="flex items-center gap-3">
                <button onclick="openModal('requestModal')" class="hidden sm:inline-block px-3 py-1.5 rounded bg-black/60 border border-white/25 text-xs font-bold text-white hover:bg-white/10 transition">Request Movie</button>
                <button onclick="enterMainPlatform()" class="px-5 py-2 rounded bg-[#E50914] hover:bg-[#F40612] text-white font-bold text-xs sm:text-sm transition flex items-center gap-2">
                    <span>Start Watching</span>
                    <i class="fa-solid fa-chevron-right text-[10px]"></i>
                </button>
            </div>
        </header>

        <!-- Landing Hero Centerpiece -->
        <main class="relative z-10 max-w-3xl mx-auto text-center px-6 py-10 flex flex-col items-center">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded bg-[#E50914]/15 border border-[#E50914]/40 text-xs text-white font-semibold mb-5">
                <span class="px-1.5 py-0.5 rounded bg-[#E50914] text-white font-black text-[10px]">N</span>
                <span>10,000+ Movies & Series • Audio + Subtitles • 144p–4K</span>
            </div>
            
            <h1 class="text-3xl sm:text-5xl md:text-6xl font-black text-white tracking-tight leading-tight">
                Unlimited movies, TV shows, anime and more.
            </h1>
            
            <p class="mt-4 text-base sm:text-xl text-gray-200 font-semibold">
                Watch anywhere. Switch audio languages & subtitles live. Free forever.
            </p>
            <p class="mt-2 text-xs sm:text-sm text-brand-muted max-w-xl">
                Stream instantly in 144p Data Saver to 4K HDR UHD or download episode-by-episode via our multi-socket cloud streamer.
            </p>

            <div class="mt-7 flex flex-col sm:flex-row items-center gap-3 w-full sm:w-auto">
                <button onclick="enterMainPlatform()" class="w-full sm:w-auto px-8 py-4 rounded bg-[#E50914] hover:bg-[#F40612] text-white font-extrabold text-base sm:text-lg transition shadow-xl flex items-center justify-center gap-2.5">
                    <span>Get Started</span>
                    <i class="fa-solid fa-chevron-right text-sm"></i>
                </button>
                <button onclick="openModal('aiModal')" class="w-full sm:w-auto px-6 py-4 rounded bg-white/10 hover:bg-white/20 border border-white/20 text-white font-bold text-sm transition flex items-center justify-center gap-2">
                    <i class="fa-solid fa-wand-magic-sparkles text-[#E50914]"></i>
                    <span>Ask CineVibe AI</span>
                </button>
            </div>

            <!-- Netflix-Style 4 Gradient Cards -->
            <div class="pt-10 grid grid-cols-2 md:grid-cols-4 gap-3.5 text-left w-full">
                <div class="p-4 rounded-xl border border-white/10" style="background:linear-gradient(149deg,#192247 0%,#210e17 96.86%)">
                    <i class="fa-solid fa-tv text-[#E50914] text-lg mb-2"></i>
                    <h4 class="text-xs font-bold text-white">Netflix Experience</h4>
                    <p class="text-[11px] text-gray-300 mt-1">Top 10 India, Continue Watching & smooth rows.</p>
                </div>
                <div class="p-4 rounded-xl border border-white/10" style="background:linear-gradient(149deg,#192247 0%,#210e17 96.86%)">
                    <i class="fa-solid fa-language text-[#E50914] text-lg mb-2"></i>
                    <h4 class="text-xs font-bold text-white">Audio + Subtitles</h4>
                    <p class="text-[11px] text-gray-300 mt-1">Switch Hindi/English tracks & CC subtitles in-player.</p>
                </div>
                <div class="p-4 rounded-xl border border-white/10" style="background:linear-gradient(149deg,#192247 0%,#210e17 96.86%)">
                    <i class="fa-solid fa-download text-[#E50914] text-lg mb-2"></i>
                    <h4 class="text-xs font-bold text-white">144p to 4K Download</h4>
                    <p class="text-[11px] text-gray-300 mt-1">Save data with 144p–720p or grab BluRay 4K.</p>
                </div>
                <div class="p-4 rounded-xl border border-white/10" style="background:linear-gradient(149deg,#192247 0%,#210e17 96.86%)">
                    <i class="fa-brands fa-telegram text-[#E50914] text-lg mb-2"></i>
                    <h4 class="text-xs font-bold text-white">Tele + Web Synced</h4>
                    <p class="text-[11px] text-gray-300 mt-1">Episode-wise web series synced live 24/7.</p>
                </div>
            </div>
        </main>

        <!-- Landing Footer -->
        <footer class="relative z-10 max-w-7xl mx-auto w-full px-6 py-4 flex flex-col sm:flex-row items-center justify-between text-xs text-brand-muted border-t border-white/10 gap-2">
            <span>&copy; 2026 CineVibe. Netflix-Inspired Cinema Platform.</span>
            <div class="flex items-center gap-4">
                <a href="javascript:void(0)" onclick="openModal('legalModal')" class="hover:text-white transition">Rights & Verification</a>
                <a href="javascript:void(0)" onclick="openModal('dmcaModal')" class="hover:text-white transition">DMCA Compliance</a>
            </div>
        </footer>
    </div>

    <!-- ========================================== -->
    <!-- SECTION 2: MAIN CINEVIBE NETFLIX PLATFORM  -->
    <!-- ========================================== -->
    <div id="mainPlatform" class="hidden min-h-screen flex flex-col bg-[#141414]">
        
        <!-- Announcement & Quick Status Ticker -->
        <div id="announcementBar" class="bg-gradient-to-r from-[#E50914]/15 via-[#181818] to-[#E50914]/15 border-b border-white/10 px-4 py-1.5 text-[11px] flex items-center justify-between gap-2">
            <div class="flex items-center gap-2 overflow-x-auto no-scrollbar whitespace-nowrap">
                <span class="px-1.5 py-0.5 rounded bg-[#E50914] text-white font-black text-[9px] uppercase">LIVE</span>
                <span id="liveStatsBanner" class="text-gray-200 font-medium">10,072+ Grouped Titles • 86,164+ Cloud Files • Multi-Audio + CC Subtitles • 144p–4K</span>
                <span id="networkHintBadge" class="hidden px-2 py-0.5 rounded-full bg-[#E50914]/20 text-white font-bold cursor-pointer" onclick="toggleDataSaverMode()"></span>
            </div>
            <div class="flex items-center gap-2 shrink-0">
                <button id="pwaInstallBtn" onclick="triggerPwaInstall()" class="hidden px-2 py-0.5 rounded bg-[#E50914] text-white font-bold text-[10px]">Install App</button>
                <button onclick="openModal('helpModal')" class="text-gray-300 hover:text-white hidden sm:inline">Help</button>
                <button onclick="document.getElementById('announcementBar').classList.add('hidden')" class="text-brand-muted hover:text-white"><i class="fa-solid fa-xmark"></i></button>
            </div>
        </div>

        <!-- Top Sticky Netflix Header -->
        <header class="sticky top-0 z-40 glass-panel border-b border-white/5 px-4 sm:px-8 py-2.5 transition">
            <div class="max-w-7xl mx-auto flex items-center justify-between gap-3">
                
                <!-- Netflix Brand Wordmark -->
                <div class="flex items-center gap-2 cursor-pointer shrink-0" onclick="enterLandingPage()">
                    <div class="w-8 h-8 rounded bg-[#E50914] flex items-center justify-center font-display text-xl font-black text-white shadow">N</div>
                    <span class="netflix-logo text-2xl sm:text-3xl font-black tracking-wider">CINEVIBE</span>
                </div>

                <!-- Main Navigation Tabs (Netflix Style) -->
                <nav class="hidden xl:flex items-center gap-1.5 text-[13px] font-medium text-[#E5E5E5]">
                    <button onclick="setCategory('')" class="px-2.5 py-1.5 rounded hover:text-white transition nav-link active-nav text-white font-bold" data-cat="">Home</button>
                    <button onclick="setCategory('series')" class="px-2.5 py-1.5 rounded hover:text-white transition nav-link" data-cat="series">TV Shows</button>
                    <button onclick="setCategory('movies')" class="px-2.5 py-1.5 rounded hover:text-white transition nav-link" data-cat="movies">Movies</button>
                    <button onclick="setCategory('anime')" class="px-2.5 py-1.5 rounded hover:text-white transition nav-link" data-cat="anime">Anime</button>
                    <button onclick="setCategory('kdrama')" class="px-2.5 py-1.5 rounded hover:text-white transition nav-link" data-cat="kdrama">K-Drama</button>
                    <button onclick="setCategory('bollywood')" class="px-2.5 py-1.5 rounded hover:text-white transition nav-link" data-cat="bollywood">Bollywood</button>
                    <button onclick="setCategory('hollywood')" class="px-2.5 py-1.5 rounded hover:text-white transition nav-link" data-cat="hollywood">Hollywood</button>
                    <button onclick="setCategory('south')" class="px-2.5 py-1.5 rounded hover:text-white transition nav-link" data-cat="south">South</button>
                    <button onclick="setCategory('4k')" class="px-2.5 py-1.5 rounded hover:text-white transition nav-link" data-cat="4k">4K UHD</button>
                </nav>

                <!-- Actions -->
                <div class="flex items-center gap-1.5 sm:gap-2.5">
                    <button onclick="checkStreamerHealth(true)" id="headerPingBtn" class="hidden md:flex items-center gap-1.5 px-2.5 py-1 rounded bg-white/5 hover:bg-white/10 text-[11px] font-semibold text-emerald-400 border border-white/10 transition" title="Live Streamer Status">
                        <span id="headerPingDot" class="w-1.5 h-1.5 rounded-full bg-emerald-400"></span>
                        <span id="headerPingText">Server</span>
                    </button>

                    <button onclick="surpriseMe()" class="flex items-center gap-1.5 px-2.5 py-1.5 rounded bg-white/5 hover:bg-[#E50914] text-white text-xs font-semibold transition" title="Play Something Random (R)">
                        <i class="fa-solid fa-shuffle text-xs"></i>
                        <span class="hidden sm:inline">Surprise</span>
                    </button>

                    <button onclick="openLibraryHub('watchlist')" class="relative flex items-center gap-1.5 px-2.5 py-1.5 rounded bg-white/5 hover:bg-white/15 text-white text-xs font-semibold transition" title="My List & History (W)">
                        <i class="fa-solid fa-bookmark text-[#E50914] text-xs"></i>
                        <span class="hidden sm:inline">My List</span>
                        <span id="watchlistBadge" class="px-1.5 py-0.2 rounded bg-[#E50914] text-white text-[10px] font-extrabold">0</span>
                    </button>

                    <button onclick="openModal('requestModal')" class="hidden sm:flex items-center gap-1.5 px-2.5 py-1.5 rounded bg-white/5 hover:bg-white/15 text-white text-xs font-semibold transition" title="Request Missing Movie/Series">
                        <i class="fa-regular fa-bell text-white text-xs"></i>
                        <span class="hidden md:inline">Request</span>
                    </button>

                    <button onclick="openModal('aiModal')" class="flex items-center gap-1.5 px-2.5 py-1.5 rounded bg-white/5 hover:bg-white/15 text-white text-xs font-semibold transition" title="Ask CineVibe AI">
                        <i class="fa-solid fa-wand-magic-sparkles text-[#E50914] text-xs"></i>
                        <span class="hidden sm:inline">AI</span>
                    </button>

                    <button onclick="cycleTheme()" class="p-2 rounded hover:bg-white/10 text-gray-300 hover:text-white transition" title="Switch Theme (T)">
                        <i class="fa-solid fa-palette text-sm"></i>
                    </button>
                    
                    <!-- Classic Netflix Profile Avatar Square (Locked & Customizable) -->
                    <button id="headerProfileBtn" onclick="openModal('settingsModal')" class="w-8 h-8 rounded bg-[#E50914] hover:brightness-110 text-white flex items-center justify-center font-bold text-xs shadow transition overflow-hidden" title="Profile & Streamer Settings">
                        <i class="fa-regular fa-face-smile text-sm"></i>
                    </button>
                </div>
            </div>
        </header>

        <!-- Main Content Body -->
        <main class="flex-1 max-w-7xl mx-auto w-full px-4 sm:px-8 py-6 space-y-6">
            
            <!-- SEARCH BAR, AUTOCOMPLETE, VOICE SEARCH & SMART FILTERS -->
            <div class="space-y-3">
                <div class="relative w-full">
                    <i class="fa-solid fa-magnifying-glass absolute left-4 top-1/2 -translate-y-1/2 text-brand-muted text-sm"></i>
                    <input type="text" id="searchInput" oninput="debouncedSearch(this.value)" 
                           onfocus="showSearchAutocomplete(this.value)"
                           onkeydown="if(event.key==='Enter'){{hideSearchAutocomplete();handleSearch(this.value);}}"
                           placeholder="Search 86,000+ movies, web series, anime, actor, OTT (Netflix/Prime), or year (Press '/')..." 
                           class="w-full pl-11 pr-28 py-3.5 rounded-2xl bg-brand-card border border-white/10 text-sm text-white placeholder-brand-muted focus:outline-none focus:border-brand-gold focus:ring-1 focus:ring-brand-gold transition shadow-inner">
                    <div class="absolute right-3 top-1/2 -translate-y-1/2 flex items-center gap-1.5">
                        <button onclick="clearSearch()" id="clearSearchBtn" class="hidden px-2 py-1 text-xs text-brand-muted hover:text-white">Clear</button>
                        <button onclick="startVoiceSearch()" id="voiceSearchBtn" class="w-8 h-8 rounded-xl bg-white/5 hover:bg-brand-gold hover:text-white text-brand-gold transition flex items-center justify-center" title="Voice Search (Hindi / English)">
                            <i class="fa-solid fa-microphone text-xs"></i>
                        </button>
                        <button onclick="openModal('shortcutsModal')" class="hidden sm:flex w-8 h-8 rounded-xl bg-white/5 hover:bg-white/10 text-brand-muted hover:text-white transition items-center justify-center text-xs font-mono" title="Keyboard Shortcuts (?)">?</button>
                    </div>

                    <!-- Live Search Autocomplete & Recent Searches Dropdown -->
                    <div id="searchAutocomplete" class="hidden absolute left-0 right-0 top-full mt-2 z-40 rounded-2xl glass-panel border border-brand-gold/30 shadow-2xl p-3 space-y-2.5 max-h-96 overflow-y-auto"></div>
                </div>

                <!-- Trending & Recent Search Chips -->
                <div id="searchQuickChips" class="flex items-center gap-1.5 overflow-x-auto no-scrollbar text-[11px]">
                    <span class="text-brand-muted shrink-0 font-semibold">Trending:</span>
                    <button onclick="quickSearch('Pushpa')" class="px-2.5 py-0.5 rounded-full bg-white/5 hover:bg-brand-gold hover:text-white text-gray-300 shrink-0 transition">🔥 Pushpa</button>
                    <button onclick="quickSearch('Mirzapur')" class="px-2.5 py-0.5 rounded-full bg-white/5 hover:bg-brand-gold hover:text-white text-gray-300 shrink-0 transition">📺 Mirzapur</button>
                    <button onclick="quickSearch('Queen of Tears')" class="px-2.5 py-0.5 rounded-full bg-white/5 hover:bg-brand-gold hover:text-white text-gray-300 shrink-0 transition">👑 Queen of Tears</button>
                    <button onclick="quickSearch('Solo Leveling')" class="px-2.5 py-0.5 rounded-full bg-white/5 hover:bg-brand-gold hover:text-white text-gray-300 shrink-0 transition">⚔️ Solo Leveling</button>
                    <button onclick="quickSearch('Stranger Things')" class="px-2.5 py-0.5 rounded-full bg-white/5 hover:bg-brand-gold hover:text-white text-gray-300 shrink-0 transition">👾 Stranger Things</button>
                    <button onclick="quickSearch('Oppenheimer')" class="px-2.5 py-0.5 rounded-full bg-white/5 hover:bg-brand-gold hover:text-white text-gray-300 shrink-0 transition">💣 Oppenheimer</button>
                    <span id="recentSearchesInline" class="flex items-center gap-1.5"></span>
                </div>

                <!-- Quick Category Pills -->
                <div class="flex items-center gap-2 overflow-x-auto no-scrollbar pb-1 text-xs">
                    <span class="text-brand-muted font-medium shrink-0">Category:</span>
                    <button onclick="setCategory('')" data-cat="" class="pill-btn px-3 py-1.5 rounded-full bg-brand-gold text-white font-bold shrink-0 transition">All Titles</button>
                    <button onclick="setCategory('movies')" data-cat="movies" class="pill-btn px-3 py-1.5 rounded-full bg-brand-card hover:bg-white/10 text-white shrink-0 transition">🎬 All Movies</button>
                    <button onclick="setCategory('series')" data-cat="series" class="pill-btn px-3 py-1.5 rounded-full bg-brand-card hover:bg-white/10 text-white shrink-0 transition">📺 Web Series</button>
                    <button onclick="setCategory('anime')" data-cat="anime" class="pill-btn px-3 py-1.5 rounded-full bg-brand-card hover:bg-white/10 text-white shrink-0 transition">⚔️ Anime</button>
                    <button onclick="setCategory('kdrama')" data-cat="kdrama" class="pill-btn px-3 py-1.5 rounded-full bg-brand-card hover:bg-white/10 text-white shrink-0 transition">👑 K-Drama</button>
                    <button onclick="setCategory('bollywood')" data-cat="bollywood" class="pill-btn px-3 py-1.5 rounded-full bg-brand-card hover:bg-white/10 text-white shrink-0 transition">🍿 Bollywood</button>
                    <button onclick="setCategory('hollywood')" data-cat="hollywood" class="pill-btn px-3 py-1.5 rounded-full bg-brand-card hover:bg-white/10 text-white shrink-0 transition">🌎 Hollywood</button>
                    <button onclick="setCategory('south')" data-cat="south" class="pill-btn px-3 py-1.5 rounded-full bg-brand-card hover:bg-white/10 text-white shrink-0 transition">🌴 South Indian</button>
                    <button onclick="setCategory('4k')" data-cat="4k" class="pill-btn px-3 py-1.5 rounded-full bg-brand-card hover:bg-white/10 text-white shrink-0 transition">💎 4K UHD</button>
                    <button onclick="toggleAdvancedFilters()" id="advFilterToggleBtn" class="px-3 py-1.5 rounded-full bg-white/10 text-brand-gold border border-brand-gold/30 hover:bg-brand-gold hover:text-white font-bold shrink-0 transition">🎛️ All Filters</button>
                    <button onclick="toggleCalendarSection()" class="px-3 py-1.5 rounded-full bg-[#E50914]/15 text-white border border-brand-gold/30 hover:bg-brand-gold hover:text-white font-bold shrink-0 transition">📅 Year & Month</button>
                </div>

                <!-- Resolution / Quality Filter Bar -->
                <div class="flex items-center gap-1.5 overflow-x-auto no-scrollbar pb-1 text-[11px]">
                    <span class="text-brand-muted font-medium shrink-0">Quality:</span>
                    <button onclick="filterByQuality('')" data-q="" class="qual-pill px-2.5 py-1 rounded-lg bg-brand-gold text-white font-bold shrink-0 transition">All</button>
                    <button onclick="filterByQuality('4K')" data-q="4K" class="qual-pill px-2.5 py-1 rounded-lg bg-white/5 hover:bg-white/10 text-white font-semibold shrink-0 transition">4K UHD</button>
                    <button onclick="filterByQuality('1440p')" data-q="1440p" class="qual-pill px-2.5 py-1 rounded-lg bg-white/5 hover:bg-white/10 text-white font-semibold shrink-0 transition">1440p (2K)</button>
                    <button onclick="filterByQuality('1080p')" data-q="1080p" class="qual-pill px-2.5 py-1 rounded-lg bg-white/5 hover:bg-white/10 text-white font-semibold shrink-0 transition">1080p FHD</button>
                    <button onclick="filterByQuality('720p')" data-q="720p" class="qual-pill px-2.5 py-1 rounded-lg bg-white/5 hover:bg-white/10 text-white font-semibold shrink-0 transition">720p HD</button>
                    <button onclick="filterByQuality('540p')" data-q="540p" class="qual-pill px-2.5 py-1 rounded-lg bg-white/5 hover:bg-white/10 text-white font-semibold shrink-0 transition">540p</button>
                    <button onclick="filterByQuality('480p')" data-q="480p" class="qual-pill px-2.5 py-1 rounded-lg bg-white/5 hover:bg-white/10 text-white font-semibold shrink-0 transition">480p SD</button>
                    <button onclick="filterByQuality('360p')" data-q="360p" class="qual-pill px-2.5 py-1 rounded-lg bg-white/5 hover:bg-white/10 text-white font-semibold shrink-0 transition">360p</button>
                    <button onclick="filterByQuality('240p')" data-q="240p" class="qual-pill px-2.5 py-1 rounded-lg bg-white/5 hover:bg-white/10 text-white font-semibold shrink-0 transition">240p</button>
                    <button onclick="filterByQuality('144p')" data-q="144p" class="qual-pill px-2.5 py-1 rounded-lg bg-white/5 hover:bg-white/10 text-white font-semibold shrink-0 transition">144p</button>
                </div>

                <!-- HDHUB4U-STYLE ADVANCED FILTERS DRAWER (Audio, Genre, OTT, Format, Size, Sort, A-Z) -->
                <div id="advancedFiltersPanel" class="hidden p-4 rounded-2xl glass-panel border border-brand-gold/25 space-y-3 text-xs">
                    <div class="flex flex-wrap items-center justify-between gap-2">
                        <h4 class="font-bold text-white flex items-center gap-2">
                            <i class="fa-solid fa-sliders text-brand-gold"></i>
                            <span>Pro Discovery Filters (HDHub4u / VegaMovies Suite)</span>
                        </h4>
                        <div class="flex items-center gap-2">
                            <button onclick="toggleDualAudioOnly()" id="btnDualOnly" class="px-2.5 py-1 rounded-lg bg-white/5 border border-white/10 text-[11px] font-semibold text-white hover:border-brand-gold transition">🔊 Dual / Hindi Only</button>
                            <button onclick="toggleNoCamOnly()" id="btnNoCam" class="px-2.5 py-1 rounded-lg bg-white/5 border border-white/10 text-[11px] font-semibold text-white hover:border-brand-gold transition">✨ No CAM / Clean Prints</button>
                            <button onclick="toggleDataSaverMode()" id="btnDataSaver" class="px-2.5 py-1 rounded-lg bg-white/5 border border-white/10 text-[11px] font-semibold text-white hover:border-brand-gold transition">📶 Data Saver (360p)</button>
                            <button onclick="toggleFamilySafe()" id="btnFamilySafe" class="px-2.5 py-1 rounded-lg bg-white/5 border border-white/10 text-[11px] font-semibold text-white hover:border-brand-gold transition">🛡️ Family Safe</button>
                            <button onclick="resetAllFilters()" class="px-2.5 py-1 rounded-lg bg-rose-500/20 text-rose-300 text-[11px] font-bold hover:bg-rose-500/30">Reset All</button>
                        </div>
                    </div>

                    <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2.5">
                        <div>
                            <label class="block text-[10px] text-brand-muted uppercase mb-1">Language / Audio</label>
                            <select id="filterLangSelect" onchange="setFacetFilter('lang', this.value)" class="w-full p-2 rounded-xl bg-brand-dark border border-white/10 text-white text-xs focus:border-brand-gold">
                                <option value="">All Languages</option>
                                <option value="hindi">Hindi / Dubbed</option>
                                <option value="dual">Dual Audio</option>
                                <option value="multi">Multi-Audio</option>
                                <option value="english">English</option>
                                <option value="tamil">Tamil</option>
                                <option value="telugu">Telugu</option>
                                <option value="malayalam">Malayalam</option>
                                <option value="kannada">Kannada</option>
                                <option value="punjabi">Punjabi</option>
                                <option value="korean">Korean</option>
                                <option value="japanese">Japanese</option>
                            </select>
                        </div>
                        <div>
                            <label class="block text-[10px] text-brand-muted uppercase mb-1">Genre</label>
                            <select id="filterGenreSelect" onchange="setFacetFilter('genre', this.value)" class="w-full p-2 rounded-xl bg-brand-dark border border-white/10 text-white text-xs focus:border-brand-gold">
                                <option value="">All Genres</option>
                                <option value="action">Action</option>
                                <option value="thriller">Thriller</option>
                                <option value="comedy">Comedy</option>
                                <option value="drama">Drama</option>
                                <option value="sci-fi">Sci-Fi</option>
                                <option value="horror">Horror</option>
                                <option value="romance">Romance</option>
                                <option value="crime">Crime</option>
                                <option value="adventure">Adventure</option>
                                <option value="animation">Animation</option>
                                <option value="mystery">Mystery</option>
                                <option value="fantasy">Fantasy</option>
                            </select>
                        </div>
                        <div>
                            <label class="block text-[10px] text-brand-muted uppercase mb-1">OTT / Platform</label>
                            <select id="filterOttSelect" onchange="setFacetFilter('ott', this.value)" class="w-full p-2 rounded-xl bg-brand-dark border border-white/10 text-white text-xs focus:border-brand-gold">
                                <option value="">All Platforms</option>
                                <option value="nf">Netflix (NF)</option>
                                <option value="amzn">Amazon Prime (AMZN)</option>
                                <option value="dsnp">Disney+ Hotstar</option>
                                <option value="zee5">ZEE5</option>
                                <option value="sonyliv">SonyLIV</option>
                                <option value="jiocinema">JioCinema</option>
                                <option value="cr">Crunchyroll</option>
                                <option value="atvp">Apple TV+</option>
                            </select>
                        </div>
                        <div>
                            <label class="block text-[10px] text-brand-muted uppercase mb-1">Rip / Codec</label>
                            <select id="filterFormatSelect" onchange="setFacetFilter('format', this.value)" class="w-full p-2 rounded-xl bg-brand-dark border border-white/10 text-white text-xs focus:border-brand-gold">
                                <option value="">All Formats</option>
                                <option value="bluray">BluRay</option>
                                <option value="web-dl">WEB-DL</option>
                                <option value="webrip">WEBRip</option>
                                <option value="hdrip">HDRip</option>
                                <option value="x265">x265 / HEVC</option>
                                <option value="10bit">10-Bit</option>
                                <option value="imax">IMAX</option>
                            </select>
                        </div>
                        <div>
                            <label class="block text-[10px] text-brand-muted uppercase mb-1">File Size Budget</label>
                            <select id="filterSizeSelect" onchange="setFacetFilter('size', this.value)" class="w-full p-2 rounded-xl bg-brand-dark border border-white/10 text-white text-xs focus:border-brand-gold">
                                <option value="">Any Size</option>
                                <option value="lt400">Under 400 MB (Mini)</option>
                                <option value="lt800">Under 800 MB</option>
                                <option value="lt1500">Under 1.5 GB</option>
                                <option value="1500-4000">1.5 GB – 4 GB</option>
                                <option value="gt4000">4 GB+ (4K / Remux)</option>
                            </select>
                        </div>
                        <div>
                            <label class="block text-[10px] text-brand-muted uppercase mb-1">Sort Results</label>
                            <select id="sortOrderSelect" onchange="setSortOrder(this.value)" class="w-full p-2 rounded-xl bg-brand-dark border border-white/10 text-white text-xs focus:border-brand-gold">
                                <option value="default">Featured / Default</option>
                                <option value="year_desc">Release Year (Newest)</option>
                                <option value="year_asc">Release Year (Oldest)</option>
                                <option value="rating_desc">IMDb Rating (High → Low)</option>
                                <option value="size_asc">File Size (Smallest First)</option>
                                <option value="size_desc">File Size (Largest First)</option>
                                <option value="az">Title (A → Z)</option>
                                <option value="za">Title (Z → A)</option>
                            </select>
                        </div>
                    </div>

                    <!-- A-Z Alphabetical Index Bar -->
                    <div id="azIndexBar" class="flex items-center gap-1 overflow-x-auto no-scrollbar pt-1 text-[11px]"></div>
                </div>

                <!-- EXPANDABLE YEAR & MONTH FILTER MATRIX -->
                <div id="calendarFilterSection" class="p-4 rounded-2xl glass-panel border border-brand-gold/20 space-y-3">
                    <div class="flex items-center justify-between">
                        <div class="flex items-center gap-2">
                            <i class="fa-solid fa-calendar-check text-brand-gold text-sm"></i>
                            <h4 class="text-xs font-bold text-white tracking-wide">Release Calendar: Filter by Year & Month</h4>
                        </div>
                        <button onclick="resetCalendarFilter()" class="text-[11px] text-brand-gold hover:underline">Reset Filters</button>
                    </div>

                    <div id="yearPillsContainer" class="flex items-center gap-2 overflow-x-auto no-scrollbar pb-1 text-xs">
                        <span class="text-brand-muted font-semibold shrink-0 text-[11px]">Year:</span>
                        <button onclick="filterByYear(null)" id="yearPillAll" class="px-2.5 py-1 rounded-lg bg-brand-gold text-white font-bold shrink-0 year-pill">All Years</button>
                    </div>

                    <div class="flex items-center gap-1.5 overflow-x-auto no-scrollbar pb-1 text-[11px]">
                        <span class="text-brand-muted font-semibold shrink-0">Month:</span>
                        <button onclick="filterByMonth(null)" id="moPillAll" class="px-2 py-0.5 rounded bg-brand-gold text-white font-bold shrink-0 month-pill">All</button>
                        <button onclick="filterByMonth(1)" id="moPill1" class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill">Jan</button>
                        <button onclick="filterByMonth(2)" id="moPill2" class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill">Feb</button>
                        <button onclick="filterByMonth(3)" id="moPill3" class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill">Mar</button>
                        <button onclick="filterByMonth(4)" id="moPill4" class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill">Apr</button>
                        <button onclick="filterByMonth(5)" id="moPill5" class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill">May</button>
                        <button onclick="filterByMonth(6)" id="moPill6" class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill">Jun</button>
                        <button onclick="filterByMonth(7)" id="moPill7" class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill">Jul</button>
                        <button onclick="filterByMonth(8)" id="moPill8" class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill">Aug</button>
                        <button onclick="filterByMonth(9)" id="moPill9" class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill">Sep</button>
                        <button onclick="filterByMonth(10)" id="moPill10" class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill">Oct</button>
                        <button onclick="filterByMonth(11)" id="moPill11" class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill">Nov</button>
                        <button onclick="filterByMonth(12)" id="moPill12" class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill">Dec</button>
                    </div>
                </div>
            </div>

            <!-- NETFLIX BILLBOARD HERO SLIDER -->
            <div id="heroSliderSection" class="relative rounded-2xl overflow-hidden h-[380px] sm:h-[490px] bg-[#181818] border border-white/10 shadow-2xl">
                <div id="sliderBackground" class="absolute inset-0 bg-cover bg-center transition-opacity duration-500 brightness-75"></div>
                <div class="absolute inset-0 bg-gradient-to-t from-[#141414] via-[#141414]/45 to-transparent"></div>
                <div class="absolute inset-0 bg-gradient-to-r from-[#141414] via-[#141414]/65 to-transparent"></div>
                
                <div class="relative z-10 h-full p-6 sm:p-12 flex flex-col justify-end max-w-2xl space-y-3">
                    <div class="flex items-center gap-2">
                        <span class="w-5 h-5 rounded bg-[#E50914] text-white font-display text-sm font-black flex items-center justify-center">N</span>
                        <span id="sliderBadge" class="text-[11px] font-black uppercase tracking-[0.22em] text-gray-200">TRENDING SERIES & FILMS</span>
                        <span id="sliderQuality" class="px-1.5 py-0.5 rounded border border-white/30 bg-black/50 text-white text-[10px] font-bold">4K</span>
                        <span id="sliderRating" class="text-xs text-emerald-400 font-bold flex items-center gap-1">
                            <span>98% Match</span> • <i class="fa-solid fa-star text-[10px] text-amber-400"></i> <span id="sliderRatingVal">8.9</span>
                        </span>
                    </div>
                    
                    <h2 id="sliderTitle" class="font-display text-4xl sm:text-6xl font-black text-white tracking-wide leading-none">Oppenheimer</h2>
                    
                    <p id="sliderDesc" class="text-xs sm:text-sm text-gray-200 line-clamp-2 sm:line-clamp-3 max-w-xl">
                        The dramatic story of American scientist J. Robert Oppenheimer and his role in the development of the atomic bomb during World War II.
                    </p>

                    <div class="pt-2 flex flex-wrap items-center gap-2.5">
                        <button id="sliderPlayBtn" onclick="openSliderMovie()" class="px-6 py-2.5 rounded-md bg-white hover:bg-white/85 text-black font-extrabold text-sm transition flex items-center gap-2 shadow">
                            <i class="fa-solid fa-play text-sm"></i>
                            <span>Play</span>
                        </button>
                        <button onclick="openSliderMovie()" class="px-5 py-2.5 rounded-md bg-zinc-500/70 hover:bg-zinc-500/50 text-white font-bold text-sm transition flex items-center gap-2">
                            <i class="fa-solid fa-circle-info text-sm"></i>
                            <span>More Info</span>
                        </button>
                        <button onclick="prevSlide()" class="p-2.5 rounded-full bg-black/50 hover:bg-black/80 border border-white/15 text-white text-xs transition" title="Previous Slide">
                            <i class="fa-solid fa-backward"></i>
                        </button>
                        <button onclick="nextSlide()" class="p-2.5 rounded-full bg-black/50 hover:bg-black/80 border border-white/15 text-white text-xs transition" title="Next Slide">
                            <i class="fa-solid fa-forward"></i>
                        </button>
                        <button onclick="toggleSliderPause()" id="sliderPauseBtn" class="p-2.5 rounded-full bg-black/50 hover:bg-black/80 border border-white/15 text-white text-xs transition" title="Pause/Play Auto-Slide">
                            <i class="fa-solid fa-pause"></i>
                        </button>
                    </div>
                </div>

                <!-- Netflix Age Rating Badge Bottom-Right -->
                <div class="hidden sm:flex items-center gap-2 absolute bottom-12 right-0 bg-black/65 border-l-2 border-white px-4 py-1 text-xs font-bold text-white">
                    <span>U/A 16+</span>
                </div>

                <!-- Slider Indicators -->
                <div class="absolute bottom-4 right-6 z-10 flex items-center gap-1.5" id="sliderDots"></div>
            </div>

            <!-- SEARCH / FILTER RESULTS GRID -->
            <div id="catalogSection" class="hidden space-y-4">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <h3 id="catalogTitle" class="text-base sm:text-lg font-bold text-white tracking-wide">Search Results</h3>
                    <div class="flex items-center gap-2">
                        <button onclick="setViewMode('grid')" id="viewGridBtn" class="px-2.5 py-1 rounded-lg bg-brand-gold text-white text-xs font-bold" title="Grid View"><i class="fa-solid fa-grip"></i></button>
                        <button onclick="setViewMode('list')" id="viewListBtn" class="px-2.5 py-1 rounded-lg bg-white/5 text-white text-xs font-bold" title="Compact List View"><i class="fa-solid fa-list"></i></button>
                        <button onclick="cycleGridDensity()" id="densityBtn" class="hidden sm:inline-block px-2.5 py-1 rounded-lg bg-white/5 text-white text-xs font-semibold" title="Grid Density">Density: 5</button>
                        <button onclick="closeSearchResults()" class="text-xs text-brand-gold hover:underline ml-1">Back to Featured</button>
                    </div>
                </div>
                <div id="catalogGrid" class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-4"></div>
                <div id="catalogLoadMoreWrap" class="hidden pt-4 text-center">
                    <button onclick="loadMoreCatalog()" id="catalogLoadMoreBtn" class="px-6 py-2.5 rounded-full bg-white/10 hover:bg-brand-gold hover:text-white text-white font-bold text-xs transition border border-white/10">
                        Load More Titles
                    </button>
                </div>
            </div>

            <!-- DYNAMIC SECTIONS CONTAINER -->
            <div id="sectionsContainer" class="space-y-10"></div>

        </main>

        <!-- Mobile Bottom Sticky Navigation Bar -->
        <nav class="lg:hidden fixed bottom-0 left-0 right-0 z-40 glass-panel border-t border-white/10 px-2 py-1.5 flex items-center justify-around text-[10px] font-bold">
            <button onclick="closeSearchResults();window.scrollTo({{top:0,behavior:'smooth'}})" class="flex flex-col items-center gap-0.5 text-brand-gold px-2 py-1">
                <i class="fa-solid fa-house text-sm"></i><span>Home</span>
            </button>
            <button onclick="document.getElementById('searchInput').focus();window.scrollTo({{top:0,behavior:'smooth'}})" class="flex flex-col items-center gap-0.5 text-gray-300 px-2 py-1">
                <i class="fa-solid fa-magnifying-glass text-sm"></i><span>Search</span>
            </button>
            <button onclick="toggleAdvancedFilters();window.scrollTo({{top:0,behavior:'smooth'}})" class="flex flex-col items-center gap-0.5 text-gray-300 px-2 py-1">
                <i class="fa-solid fa-sliders text-sm"></i><span>Filters</span>
            </button>
            <button onclick="openLibraryHub('watchlist')" class="flex flex-col items-center gap-0.5 text-gray-300 px-2 py-1">
                <i class="fa-solid fa-heart text-sm text-rose-400"></i><span>My Hub</span>
            </button>
            <button onclick="openModal('requestModal')" class="flex flex-col items-center gap-0.5 text-gray-300 px-2 py-1">
                <i class="fa-solid fa-paper-plane text-sm"></i><span>Request</span>
            </button>
        </nav>

        <!-- Main Platform Footer -->
        <footer class="mt-16 border-t border-white/5 bg-brand-dark py-10 px-6 sm:px-12 text-xs text-brand-muted">
            <div class="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-4 gap-8">
                <div class="space-y-3">
                    <div class="flex items-center gap-2.5">
                        <div class="w-7 h-7 rounded-lg bg-brand-gold flex items-center justify-center text-black font-bold text-xs">CV</div>
                        <span class="font-cinematic text-lg font-bold text-white">CINE<span class="text-brand-gold">VIBE</span></span>
                    </div>
                    <p class="text-[11px] leading-relaxed">
                        Authorized high-speed movie discovery and cloud media delivery platform. High-definition 4K HDR & 144p Data Saver streams powered by multi-socket technology.
                    </p>
                </div>
                <div>
                    <h5 class="text-white font-bold mb-2.5 text-xs uppercase tracking-wider">Browse Collections</h5>
                    <ul class="space-y-1.5 text-[11px]">
                        <li><a href="javascript:void(0)" onclick="setCategory('movies')" class="hover:text-white">All Movies</a></li>
                        <li><a href="javascript:void(0)" onclick="setCategory('series')" class="hover:text-white">Web Series (Episode-Wise)</a></li>
                        <li><a href="javascript:void(0)" onclick="setCategory('4k')" class="hover:text-white">4K UHD Ultra HD</a></li>
                        <li><a href="javascript:void(0)" onclick="setCategory('bollywood')" class="hover:text-white">Hindi Cinema</a></li>
                        <li><a href="javascript:void(0)" onclick="setCategory('south')" class="hover:text-white">South Indian Dubbed</a></li>
                        <li><a href="javascript:void(0)" onclick="setCategory('kdrama')" class="hover:text-white">Korean Dramas</a></li>
                        <li><a href="javascript:void(0)" onclick="setCategory('anime')" class="hover:text-white">Anime Series</a></li>
                    </ul>
                </div>
                <div>
                    <h5 class="text-white font-bold mb-2.5 text-xs uppercase tracking-wider">Customer Help & Legal</h5>
                    <ul class="space-y-1.5 text-[11px]">
                        <li><a href="javascript:void(0)" onclick="openModal('requestModal')" class="hover:text-white">Request Movie / Series</a></li>
                        <li><a href="javascript:void(0)" onclick="openModal('helpModal')" class="hover:text-white">How to Download & Play MKV</a></li>
                        <li><a href="javascript:void(0)" onclick="openModal('shortcutsModal')" class="hover:text-white">Keyboard Shortcuts (?)</a></li>
                        <li><a href="javascript:void(0)" onclick="openModal('legalModal')" class="hover:text-white">Rights Verification</a></li>
                        <li><a href="javascript:void(0)" onclick="openModal('dmcaModal')" class="hover:text-white">DMCA Takedown</a></li>
                        <li><a href="javascript:void(0)" onclick="openModal('settingsModal')" class="hover:text-white">Streamer Settings</a></li>
                    </ul>
                </div>
                <div>
                    <h5 class="text-white font-bold mb-2.5 text-xs uppercase tracking-wider">Streaming Engine</h5>
                    <p class="text-[11px] leading-relaxed mb-2">Connected to CineVibe Cloud Multi-Socket Streamer (24/7 Online).</p>
                    <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-[10px] font-bold">
                        <span class="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse"></span>
                        <span>8 Socket Multi-Session Online</span>
                    </div>
                    <div class="mt-2">
                        <a href="https://t.me/auth_Dhruvit" target="_blank" rel="noopener" class="inline-flex items-center gap-1.5 text-[11px] text-[#229ED9] hover:underline">
                            <i class="fa-brands fa-telegram"></i> Join Updates Channel (@auth_Dhruvit)
                        </a>
                    </div>
                </div>
            </div>
            <div class="max-w-7xl mx-auto mt-8 pt-4 border-t border-white/5 flex flex-col sm:flex-row items-center justify-between text-[11px] gap-2">
                <span>&copy; 2026 CineVibe. Crafted with passion for cinema lovers.</span>
                <span>Powered by CineVibe ByteStreamer & Gemini AI.</span>
            </div>
        </footer>
    </div>

    <!-- ========================================== -->
    <!-- MODAL 1: MOVIE DETAILS & STREAMING (FULL) -->
    <!-- ========================================== -->
    <div id="movieDetailsModal" onclick="if(event.target===this) closeModal('movieDetailsModal')" class="hidden fixed inset-0 z-50 overflow-y-auto bg-black/80 backdrop-blur-md flex items-center justify-center p-2 sm:p-4">
        <div class="relative w-full max-w-4xl rounded-3xl overflow-hidden bg-brand-card border border-white/10 shadow-2xl text-left my-4 sm:my-8">
            
            <button onclick="closeModal('movieDetailsModal')" class="absolute top-4 right-4 z-20 w-8 h-8 rounded-full bg-black/70 hover:bg-black text-white flex items-center justify-center transition border border-white/10">
                <i class="fa-solid fa-xmark text-sm"></i>
            </button>

            <!-- Backdrop Header -->
            <div class="relative h-64 sm:h-80 w-full overflow-hidden bg-brand-dark">
                <div id="modalBackdrop" class="absolute inset-0 bg-cover bg-center brightness-75 transition-all duration-500"></div>
                <div class="absolute inset-0 bg-gradient-to-t from-brand-card via-brand-card/45 to-transparent"></div>
                
                <div class="absolute bottom-5 left-5 right-5 flex items-end gap-4 sm:gap-5">
                    <img id="modalPoster" src="" referrerpolicy="no-referrer" alt="" onclick="openPosterLightbox()" title="Click to zoom poster"
                         class="w-24 sm:w-32 h-36 sm:h-48 object-cover rounded-xl shadow-2xl border-2 border-white/15 shrink-0 bg-brand-dark cursor-zoom-in hover:scale-105 transition">
                    <div class="space-y-1.5 min-w-0 flex-1">
                        <div class="flex flex-wrap items-center gap-1.5 sm:gap-2">
                            <span class="text-xs font-extrabold text-emerald-400">98% Match</span>
                            <span id="modalYear" class="text-xs text-gray-200 font-bold">2024</span>
                            <span class="px-1.5 py-0.5 rounded border border-white/30 bg-black/50 text-[10px] font-bold text-gray-200">U/A 16+</span>
                            <span id="modalRuntime" class="text-xs text-brand-muted font-medium">• 2h 45m</span>
                            <span id="modalQuality" class="px-2 py-0.5 rounded bg-brand-gold text-white font-extrabold text-[10px]">4K UHD</span>
                            <span id="modalAudioBadge" class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 font-bold text-[10px]">Multi-Audio</span>
                            <span id="modalRating" class="px-1.5 py-0.5 rounded bg-black/60 text-amber-400 font-bold text-xs flex items-center gap-1">
                                <i class="fa-solid fa-star text-[10px]"></i> 8.9
                            </span>
                        </div>
                        <h2 id="modalTitle" class="text-xl sm:text-3xl font-extrabold text-white leading-tight line-clamp-2">Movie Title</h2>
                        <p id="modalOriginalTitle" class="text-[11px] text-brand-muted line-clamp-1 font-mono"></p>
                    </div>
                </div>
            </div>

            <!-- Modal Content -->
            <div class="p-5 sm:p-6 space-y-5">
                <!-- Quick Customer Action Toolbar -->
                <div class="flex flex-wrap items-center justify-between gap-2 pb-3 border-b border-white/10">
                    <div class="flex flex-wrap items-center gap-1.5">
                        <button onclick="toggleCurrentWatchlist()" id="modalWatchlistBtn" class="px-3 py-1.5 rounded-xl bg-white/5 hover:bg-white/10 text-xs font-bold text-white border border-white/10 flex items-center gap-1.5 transition">
                            <i class="fa-regular fa-heart text-rose-400"></i><span>Save Watchlist</span>
                        </button>
                        <button onclick="toggleCurrentWatched()" id="modalWatchedBtn" class="px-3 py-1.5 rounded-xl bg-white/5 hover:bg-white/10 text-xs font-bold text-white border border-white/10 flex items-center gap-1.5 transition">
                            <i class="fa-regular fa-circle-check text-emerald-400"></i><span>Mark Watched</span>
                        </button>
                        <button onclick="openTrailerModal()" class="px-3 py-1.5 rounded-xl bg-rose-500/15 hover:bg-rose-500/25 text-rose-300 border border-rose-500/30 text-xs font-bold flex items-center gap-1.5 transition">
                            <i class="fa-brands fa-youtube"></i><span>Trailer</span>
                        </button>
                        <button onclick="openSubtitleSearch()" class="px-3 py-1.5 rounded-xl bg-white/5 hover:bg-white/10 text-xs font-semibold text-gray-200 border border-white/10 flex items-center gap-1.5 transition">
                            <i class="fa-solid fa-closed-captioning text-brand-gold"></i><span>Subtitles</span>
                        </button>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <!-- User Star Rating -->
                        <div id="userStarRatingBox" class="flex items-center gap-0.5 px-2 py-1 rounded-xl bg-white/5 border border-white/10 text-xs" title="Rate this title"></div>
                        <button onclick="shareWhatsApp()" class="w-8 h-8 rounded-xl bg-emerald-500/15 hover:bg-emerald-500/30 text-emerald-400 flex items-center justify-center transition" title="Share on WhatsApp"><i class="fa-brands fa-whatsapp"></i></button>
                        <button onclick="openQrModal()" class="w-8 h-8 rounded-xl bg-white/5 hover:bg-white/10 text-white flex items-center justify-center transition" title="QR Code for Mobile"><i class="fa-solid fa-qrcode"></i></button>
                        <button onclick="copyShareDeepLink()" class="w-8 h-8 rounded-xl bg-white/5 hover:bg-white/10 text-brand-gold flex items-center justify-center transition" title="Copy Share Link"><i class="fa-solid fa-share-nodes"></i></button>
                        <button onclick="openReportModal()" class="w-8 h-8 rounded-xl bg-rose-500/10 hover:bg-rose-500/25 text-rose-400 flex items-center justify-center transition" title="Report Broken Link / Audio Issue"><i class="fa-solid fa-flag text-xs"></i></button>
                    </div>
                </div>

                <p id="modalOverview" class="text-xs sm:text-sm text-brand-muted leading-relaxed font-normal"></p>

                <!-- Technical MediaInfo + ETA Grid -->
                <div id="mediaInfoStrip" class="grid grid-cols-2 sm:grid-cols-5 gap-2.5 p-3.5 rounded-2xl bg-brand-dark/80 border border-white/10 text-[11px]"></div>

                <!-- Metadata Grid (Director & Cast Click-to-Filter) -->
                <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 p-4 rounded-xl bg-white/5 border border-white/5 text-[11px]">
                    <div>
                        <span class="text-brand-muted block text-[10px] uppercase mb-1">Director</span>
                        <div id="modalDirector" class="font-bold text-white"></div>
                    </div>
                    <div>
                        <span class="text-brand-muted block text-[10px] uppercase mb-1">Audio Languages</span>
                        <span id="modalLanguages" class="font-bold text-white">English, Hindi</span>
                    </div>
                    <div>
                        <span class="text-brand-muted block text-[10px] uppercase mb-1">Cast & Genres (Click to Filter)</span>
                        <div id="modalCastChips" class="flex flex-wrap gap-1"></div>
                    </div>
                </div>

                <!-- SERIES / ANIME / K-DRAMA EPISODE EXPLORER -->
                <div id="seriesEpisodeExplorer" class="hidden p-4 rounded-2xl bg-brand-dark/90 border border-brand-gold/25 space-y-3">
                    <div class="flex flex-wrap items-center justify-between gap-2">
                        <div class="flex items-center gap-2">
                            <i class="fa-solid fa-layer-group text-brand-gold text-xs"></i>
                            <span class="text-xs font-extrabold text-white tracking-wide">Seasons & Episodes</span>
                            <span id="seriesSyncBadge" class="hidden text-[10px] px-2 py-0.5 rounded-full bg-white/10 text-brand-gold font-semibold">
                                <i class="fa-solid fa-spinner fa-spin mr-1"></i>Loading all episodes...
                            </span>
                        </div>
                        <div class="flex items-center gap-2">
                            <button onclick="stepEpisode(-1)" id="prevEpBtn" class="px-2 py-1 rounded-lg bg-white/5 hover:bg-white/15 text-[11px] font-bold text-white transition">← Prev Ep</button>
                            <span id="selectedEpisodeBadge" class="text-[11px] font-bold text-brand-gold">Season 1 • Episode 1</span>
                            <button onclick="stepEpisode(1)" id="nextEpBtn" class="px-2 py-1 rounded-lg bg-white/5 hover:bg-white/15 text-[11px] font-bold text-white transition">Next Ep →</button>
                        </div>
                    </div>
                    <div id="seasonTabsContainer" class="flex items-center gap-2 overflow-x-auto no-scrollbar pb-1"></div>
                    <div id="episodeListContainer" class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-2 max-h-56 overflow-y-auto pr-1"></div>
                </div>

                <!-- RESOLUTION / QUALITY SELECTOR (144p TO 4K) + MIRROR SERVER -->
                <div id="resolutionSelectorBox" class="p-4 rounded-2xl bg-white/5 border border-white/10 space-y-3">
                    <div class="flex flex-wrap items-center justify-between gap-2">
                        <span class="text-xs font-bold text-white flex items-center gap-2">
                            <i class="fa-solid fa-sliders text-brand-gold text-xs"></i>
                            <span>Select Resolution (144p to 4K)</span>
                        </span>
                        <span id="selectedVariantInfo" class="text-[11px] font-mono text-brand-gold font-bold">1080p • Direct</span>
                    </div>
                    <div id="resolutionButtonsContainer" class="flex flex-wrap gap-2"></div>
                    <!-- Mirror Server Selector -->
                    <div class="pt-2 border-t border-white/10 flex flex-wrap items-center gap-2 text-[11px]">
                        <span class="text-brand-muted font-semibold">Server Mirror:</span>
                        <button onclick="setActiveMirror('primary')" data-mirror="primary" class="mirror-btn px-2.5 py-1 rounded-lg bg-brand-gold text-white font-bold">Mirror 1 (Cloud Primary)</button>
                        <button onclick="setActiveMirror('direct')" data-mirror="direct" class="mirror-btn px-2.5 py-1 rounded-lg bg-white/5 text-white hover:bg-white/10 font-semibold">Mirror 2 (Direct File)</button>
                        <button onclick="setActiveMirror('vlc')" data-mirror="vlc" class="mirror-btn px-2.5 py-1 rounded-lg bg-white/5 text-white hover:bg-white/10 font-semibold">📱 VLC / MX Player</button>
                    </div>
                </div>

                <!-- IN-PAGE NETFLIX VIDEO PLAYER (AUDIO SWITCH + EMBEDDED/LOCAL SUBTITLES + RESUME) -->
                <div id="inlineVideoPlayerWrap" class="hidden rounded-2xl overflow-hidden bg-black border border-[#E50914]/50 p-3 space-y-2.5">
                    <div class="flex flex-wrap items-center justify-between gap-2 text-xs">
                        <div class="flex items-center gap-2 min-w-0">
                            <span class="px-1.5 py-0.5 rounded bg-[#E50914] text-white font-display text-xs leading-none">N</span>
                            <span id="inlinePlayerTitle" class="font-bold text-white truncate">CineVibe Player</span>
                            <span id="inlineTrackStatus" class="hidden sm:inline px-2 py-0.5 rounded bg-white/10 text-[10px] text-gray-300 font-semibold">Checking tracks...</span>
                        </div>
                        <div class="flex items-center gap-2">
                            <select onchange="setPlaybackSpeed(this.value)" class="px-2 py-1 rounded bg-[#181818] border border-white/15 text-[11px] text-white" title="Playback Speed">
                                <option value="1">1.0x</option>
                                <option value="1.25">1.25x</option>
                                <option value="1.5">1.5x</option>
                                <option value="2">2.0x</option>
                            </select>
                            <button onclick="closeInlinePlayer()" class="px-2.5 py-1 rounded bg-[#E50914]/25 hover:bg-[#E50914] text-white text-[11px] font-bold transition">Close</button>
                        </div>
                    </div>
                    <video id="inlineVideoEl" controls playsinline preload="auto" class="w-full max-h-80 rounded-xl bg-black"></video>
                    <!-- Inline Stream Status / Recovery Banner -->
                    <div id="inlinePlayerAlert" class="hidden p-2.5 rounded-xl bg-amber-500/15 border border-amber-500/30 text-[11px] text-amber-200 flex flex-wrap items-center justify-between gap-2">
                        <span id="inlinePlayerAlertText">Buffering or silent audio? Switch to AAC Audio or open Watch Tab.</span>
                        <div class="flex flex-wrap gap-1.5">
                            <button type="button" onclick="switchInlineAudio(document.getElementById('inlineAudioSelect')?.value || '0')" class="px-2.5 py-1 rounded bg-[#E50914] text-white font-bold">🔊 Fix Audio (AAC)</button>
                            <button type="button" onclick="triggerStream('stream')" class="px-2.5 py-1 rounded bg-white/15 text-white font-bold">Open Watch Tab</button>
                            <button type="button" onclick="triggerStream('download')" class="px-2.5 py-1 rounded bg-emerald-600 text-white font-bold">Fast Download</button>
                        </div>
                    </div>
                    <!-- Live Audio Language & Subtitle Track Controls -->
                    <div class="flex flex-wrap items-center gap-2 pt-1 text-[11px] bg-[#141414] p-2.5 rounded-xl border border-white/10">
                        <label class="flex items-center gap-1.5 text-gray-300 font-semibold">
                            <span>🎧 Audio:</span>
                            <select id="inlineAudioSelect" onchange="switchInlineAudio(this.value)" class="px-2 py-1 rounded bg-[#222] border border-white/15 text-white font-semibold max-w-[170px]">
                                <option value="">Default Audio</option>
                            </select>
                        </label>
                        <button type="button" id="inlineFixAudioBtn" onclick="switchInlineAudio(document.getElementById('inlineAudioSelect')?.value || '0')" class="px-2.5 py-1 rounded bg-[#E50914]/90 hover:bg-[#E50914] text-white font-bold transition" title="Fix silent AC3/DTS/EAC3 audio in browser">
                            🔊 Fix Audio (AAC)
                        </button>
                        <label class="flex items-center gap-1.5 text-gray-300 font-semibold">
                            <span>💬 Subtitles:</span>
                            <select id="inlineSubSelect" onchange="switchInlineSubtitle(this.value)" class="px-2 py-1 rounded bg-[#222] border border-white/15 text-white font-semibold max-w-[170px]">
                                <option value="off">Off</option>
                            </select>
                        </label>
                        <label class="cursor-pointer px-2.5 py-1 rounded bg-white/10 hover:bg-white/20 text-white font-semibold transition ml-auto">
                            + Load SRT/VTT
                            <input type="file" accept=".vtt,.srt" onchange="loadInlineLocalSub(this)" class="hidden">
                        </label>
                    </div>
                </div>

                <!-- STREAM / DOWNLOAD ACTION BUTTONS -->
                <div class="pt-1 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5">
                    <button onclick="openInlinePlayer()" class="py-3 px-4 rounded-xl bg-white hover:bg-white/85 text-black font-extrabold text-xs transition flex items-center justify-center gap-2 shadow">
                        <i class="fa-solid fa-play"></i>
                        <span>PLAY IN-PAGE</span>
                    </button>
                    <button onclick="triggerStream('stream')" class="py-3 px-4 rounded-xl bg-white/10 hover:bg-white/20 text-white font-extrabold text-xs transition flex items-center justify-center gap-2 border border-white/10">
                        <i class="fa-solid fa-up-right-from-square"></i>
                        <span>WATCH PLAYER TAB</span>
                    </button>
                    <button onclick="triggerStream('download')" class="py-3 px-4 rounded-xl bg-emerald-500/20 hover:bg-emerald-500/30 text-emerald-300 border border-emerald-500/30 font-extrabold text-xs transition flex items-center justify-center gap-2">
                        <i class="fa-solid fa-download"></i>
                        <span>FAST DOWNLOAD (8X)</span>
                    </button>
                    <div class="flex gap-2">
                        <button onclick="openTelegramBot()" class="flex-1 py-3 px-3 rounded-xl bg-[#229ED9]/20 hover:bg-[#229ED9]/30 text-[#229ED9] border border-[#229ED9]/30 font-extrabold text-xs transition flex items-center justify-center gap-1.5" title="Get in Telegram Bot">
                            <i class="fa-brands fa-telegram"></i><span>TG BOT</span>
                        </button>
                        <button onclick="copyStreamLink()" class="px-3.5 py-3 rounded-xl bg-white/5 hover:bg-white/10 text-brand-muted hover:text-white transition" title="Copy Stream Link">
                            <i class="fa-solid fa-link"></i>
                        </button>
                        <button onclick="copyTelegramPost()" class="px-3.5 py-3 rounded-xl bg-white/5 hover:bg-white/10 text-brand-muted hover:text-white transition" title="Copy Formatted Telegram Post">
                            <i class="fa-solid fa-copy"></i>
                        </button>
                    </div>
                </div>

                <!-- Private Notes -->
                <div class="p-3 rounded-xl bg-white/5 border border-white/5 space-y-1.5">
                    <div class="flex items-center justify-between text-[11px]">
                        <span class="text-brand-muted font-semibold"><i class="fa-solid fa-note-sticky text-brand-gold mr-1"></i>Personal Note (Saved Locally)</span>
                        <span id="noteSavedStatus" class="text-emerald-400 text-[10px]"></span>
                    </div>
                    <input type="text" id="movieNoteInput" onchange="saveMovieNote(this.value)" placeholder="Write a note (e.g. 'Watch on weekend with family' or 'Good Hindi dub')..."
                           class="w-full px-3 py-2 rounded-lg bg-brand-dark border border-white/10 text-xs text-white focus:outline-none focus:border-brand-gold">
                </div>

                <!-- SIMILAR & FRANCHISE RECOMMENDATIONS -->
                <div id="similarMoviesSection" class="hidden space-y-2.5 pt-2 border-t border-white/10">
                    <h4 class="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
                        <i class="fa-solid fa-wand-magic-sparkles text-brand-gold"></i>
                        <span>Similar & Related Titles</span>
                    </h4>
                    <div id="similarMoviesGrid" class="flex gap-3 overflow-x-auto no-scrollbar pb-1"></div>
                </div>
            </div>
        </div>
    </div>

    <!-- ========================================== -->
    <!-- MODAL 2: CINEVIBE AI SEARCH ASSISTANT      -->
    <!-- ========================================== -->
    <div id="aiModal" onclick="if(event.target===this) closeModal('aiModal')" class="hidden fixed inset-0 z-50 overflow-y-auto bg-black/85 backdrop-blur-md flex items-center justify-center p-4">
        <div class="relative w-full max-w-xl rounded-3xl bg-brand-card border border-brand-gold/30 p-6 space-y-4 shadow-2xl text-left">
            <div class="flex items-center justify-between">
                <div class="flex items-center gap-2.5">
                    <div class="w-8 h-8 rounded-lg bg-brand-gold flex items-center justify-center text-brand-black text-sm">
                        <i class="fa-solid fa-wand-magic-sparkles"></i>
                    </div>
                    <div>
                        <h3 class="text-sm font-bold text-white">CineVibe AI Movie Discovery</h3>
                        <span class="text-[10px] text-brand-muted">Ask anything in natural Hindi, Hinglish or English</span>
                    </div>
                </div>
                <button onclick="closeModal('aiModal')" class="text-brand-muted hover:text-white"><i class="fa-solid fa-xmark text-sm"></i></button>
            </div>

            <!-- AI Mood Presets -->
            <div class="flex flex-wrap gap-1.5 text-[11px]">
                <button onclick="runAiPreset('Best 2024 Hindi action movies')" class="px-2.5 py-1 rounded-full bg-white/5 hover:bg-brand-gold hover:text-white text-gray-200 transition">🔥 Hindi Action</button>
                <button onclick="runAiPreset('Mind bending sci-fi 4K movies')" class="px-2.5 py-1 rounded-full bg-white/5 hover:bg-brand-gold hover:text-white text-gray-200 transition">🧠 Sci-Fi 4K</button>
                <button onclick="runAiPreset('Best romantic kdrama to binge')" class="px-2.5 py-1 rounded-full bg-white/5 hover:bg-brand-gold hover:text-white text-gray-200 transition">👑 Binge K-Drama</button>
                <button onclick="runAiPreset('Dark fantasy action anime')" class="px-2.5 py-1 rounded-full bg-white/5 hover:bg-brand-gold hover:text-white text-gray-200 transition">⚔️ Dark Anime</button>
                <button onclick="runAiPreset('Family comedy movie night')" class="px-2.5 py-1 rounded-full bg-white/5 hover:bg-brand-gold hover:text-white text-gray-200 transition">🍿 Family Night</button>
            </div>

            <div class="relative">
                <textarea id="aiQueryInput" rows="3" 
                          placeholder="e.g. 'Mujhe 2024 ki action movies dikhao jisme revenge story ho' or 'Suggest best anime of 2023'..." 
                          class="w-full p-3.5 rounded-xl bg-brand-dark border border-white/10 text-xs text-white placeholder-brand-muted focus:outline-none focus:border-brand-gold transition resize-none"></textarea>
                <button onclick="askGeminiAI()" id="aiSubmitBtn" class="mt-2 w-full py-2.5 rounded-xl bg-brand-gold text-white font-extrabold text-xs hover:bg-brand-goldDark transition flex items-center justify-center gap-2">
                    <i class="fa-solid fa-sparkles"></i>
                    <span>Ask CineVibe AI</span>
                </button>
            </div>

            <div id="aiResponseContainer" class="hidden p-4 rounded-xl bg-white/5 border border-white/5 space-y-3">
                <div class="flex items-center gap-2 text-xs text-brand-gold font-bold">
                    <i class="fa-solid fa-robot"></i>
                    <span>AI Recommendation:</span>
                </div>
                <p id="aiAnswerText" class="text-xs text-white leading-relaxed font-normal whitespace-pre-line"></p>
                <div id="aiMatchedCards" class="pt-2"></div>
            </div>
        </div>
    </div>

    <!-- ========================================== -->
    <!-- MODAL 3: STREAM, THEME & API SETTINGS      -->
    <!-- ========================================== -->
    <div id="settingsModal" onclick="if(event.target===this) closeModal('settingsModal')" class="hidden fixed inset-0 z-50 overflow-y-auto bg-black/85 backdrop-blur-md flex items-center justify-center p-4">
        <div class="relative w-full max-w-md rounded-3xl bg-brand-card border border-white/10 p-6 space-y-4 shadow-2xl text-left">
            <div class="flex items-center justify-between">
                <h3 class="text-sm font-bold text-white flex items-center gap-2">
                    <i class="fa-solid fa-sliders text-brand-gold"></i>
                    <span>Engine, Theme & Stream Settings</span>
                </h3>
                <button onclick="closeModal('settingsModal')" class="text-brand-muted hover:text-white"><i class="fa-solid fa-xmark text-sm"></i></button>
            </div>

            <div class="space-y-3 text-xs">
                <div class="p-3 rounded-xl bg-white/5 border border-white/10 space-y-2">
                    <div class="flex items-center justify-between">
                        <span class="font-bold text-white">👤 Profile Avatar (Locked)</span>
                        <span class="text-[10px] text-emerald-400 font-semibold">Saved Locally</span>
                    </div>
                    <div class="flex flex-wrap gap-2" id="profilePresetPicker">
                        <button type="button" onclick="selectProfilePreset('smiley')" data-avatar="smiley" class="prof-preset w-9 h-9 rounded-lg bg-[#E50914] text-white flex items-center justify-center border-2 border-transparent" title="Netflix Smiley"><i class="fa-regular fa-face-smile text-base"></i></button>
                        <button type="button" onclick="selectProfilePreset('crown')" data-avatar="crown" class="prof-preset w-9 h-9 rounded-lg bg-amber-500 text-black flex items-center justify-center border-2 border-transparent" title="VIP Crown"><i class="fa-solid fa-crown text-base"></i></button>
                        <button type="button" onclick="selectProfilePreset('bolt')" data-avatar="bolt" class="prof-preset w-9 h-9 rounded-lg bg-sky-500 text-white flex items-center justify-center border-2 border-transparent" title="Turbo"><i class="fa-solid fa-bolt text-base"></i></button>
                        <button type="button" onclick="selectProfilePreset('film')" data-avatar="film" class="prof-preset w-9 h-9 rounded-lg bg-emerald-600 text-white flex items-center justify-center border-2 border-transparent" title="Cinema"><i class="fa-solid fa-film text-base"></i></button>
                        <button type="button" onclick="selectProfilePreset('dragon')" data-avatar="dragon" class="prof-preset w-9 h-9 rounded-lg bg-purple-600 text-white flex items-center justify-center border-2 border-transparent" title="Anime"><i class="fa-solid fa-dragon text-base"></i></button>
                    </div>
                    <input type="url" id="profileCustomUrlInput" placeholder="Optional custom avatar image URL (leave blank for locked icon)" class="w-full p-2 rounded-lg bg-brand-dark border border-white/10 text-white text-[11px] focus:outline-none focus:border-brand-gold">
                </div>
                <div>
                    <label class="block text-brand-muted mb-1 text-[11px]">Cinema Theme:</label>
                    <div class="grid grid-cols-4 gap-1.5">
                        <button onclick="applyTheme('default')" class="py-1.5 rounded-lg bg-[#141414] border border-[#E50914] text-[#E50914] font-bold text-[10px]">Netflix</button>
                        <button onclick="applyTheme('oled')" class="py-1.5 rounded-lg bg-black border border-white/20 text-white font-bold text-[10px]">OLED</button>
                        <button onclick="applyTheme('gold')" class="py-1.5 rounded-lg bg-[#080808] border border-amber-400/50 text-[#E50914] font-bold text-[10px]">Gold</button>
                        <button onclick="applyTheme('midnight')" class="py-1.5 rounded-lg bg-[#060b16] border border-sky-400/50 text-sky-300 font-bold text-[10px]">Midnight</button>
                    </div>
                </div>
                <div>
                    <label class="block text-brand-muted mb-1 text-[11px]">Cloud Bot Streamer Address (HF Spaces / Cloud):</label>
                    <input type="text" id="botBaseUrlInput" placeholder="https://your-name-cinevibe.hf.space" class="w-full p-2.5 rounded-xl bg-brand-dark border border-white/10 text-white font-mono text-xs focus:outline-none focus:border-brand-gold">
                    <span class="text-[10px] text-brand-muted">Tip: Paste your Hugging Face Space URL (<code>https://user-space.hf.space</code>) or pass <code>?api=...</code> in URL</span>
                </div>
                <div>
                    <label class="block text-brand-muted mb-1 text-[11px]">Gemini API Key (Optional for AI Search):</label>
                    <input type="password" id="geminiApiKeyInput" class="w-full p-2.5 rounded-xl bg-brand-dark border border-white/10 text-white font-mono text-xs focus:outline-none focus:border-brand-gold">
                </div>
                <div class="p-3 rounded-xl bg-white/5 border border-white/10 flex items-center justify-between gap-2">
                    <div>
                        <span class="font-bold text-white block">⚡ Low-End Smooth Mode (Zero Lag)</span>
                        <span class="text-[10px] text-brand-muted">Disables blur/animations for 60fps scrolling on budget phones</span>
                    </div>
                    <button onclick="toggleLiteMode()" id="liteModeToggleBtn" class="px-3 py-1 rounded-lg bg-white/10 text-white font-bold text-[11px] shrink-0">AUTO</button>
                </div>
                <div class="pt-1 flex items-center justify-between">
                    <button onclick="refreshAllCaches()" class="text-[11px] text-brand-gold hover:underline font-semibold">Refresh Live Catalog & Index</button>
                    <button onclick="checkStreamerHealth(true)" class="text-[11px] text-emerald-400 hover:underline font-semibold">Test Streamer Ping</button>
                </div>
            </div>

            <div class="pt-2 flex justify-end gap-2">
                <button onclick="closeModal('settingsModal')" class="px-4 py-2 rounded-xl bg-white/5 text-xs text-brand-muted hover:text-white">Cancel</button>
                <button onclick="saveSettings()" class="px-5 py-2 rounded-xl bg-brand-gold text-white font-bold text-xs hover:bg-brand-goldDark">Save Settings</button>
            </div>
        </div>
    </div>

    <!-- ========================================== -->
    <!-- MODAL 4: PERSONAL CINEMA HUB (WATCHLIST / CONTINUE / HISTORY / BACKUP) -->
    <!-- ========================================== -->
    <div id="libraryHubModal" onclick="if(event.target===this) closeModal('libraryHubModal')" class="hidden fixed inset-0 z-50 overflow-y-auto bg-black/85 backdrop-blur-md flex items-center justify-center p-4">
        <div class="relative w-full max-w-3xl rounded-3xl bg-brand-card border border-brand-gold/25 p-6 space-y-4 shadow-2xl text-left my-8">
            <div class="flex items-center justify-between">
                <h3 class="text-base font-extrabold text-white flex items-center gap-2">
                    <i class="fa-solid fa-bookmark text-brand-gold"></i>
                    <span>My Cinema Hub</span>
                </h3>
                <button onclick="closeModal('libraryHubModal')" class="text-brand-muted hover:text-white"><i class="fa-solid fa-xmark text-sm"></i></button>
            </div>

            <div class="flex items-center gap-2 overflow-x-auto no-scrollbar pb-1 text-xs border-b border-white/10">
                <button onclick="switchHubTab('watchlist')" data-hub="watchlist" class="hub-tab px-3 py-2 font-bold text-brand-gold border-b-2 border-brand-gold shrink-0">❤️ Watchlist</button>
                <button onclick="switchHubTab('continue')" data-hub="continue" class="hub-tab px-3 py-2 font-bold text-brand-muted hover:text-white shrink-0">▶️ Continue Watching</button>
                <button onclick="switchHubTab('watched')" data-hub="watched" class="hub-tab px-3 py-2 font-bold text-brand-muted hover:text-white shrink-0">✔ Watched</button>
                <button onclick="switchHubTab('downloads')" data-hub="downloads" class="hub-tab px-3 py-2 font-bold text-brand-muted hover:text-white shrink-0">⬇️ Downloads</button>
                <button onclick="switchHubTab('requests')" data-hub="requests" class="hub-tab px-3 py-2 font-bold text-brand-muted hover:text-white shrink-0">📩 My Requests</button>
                <button onclick="switchHubTab('backup')" data-hub="backup" class="hub-tab px-3 py-2 font-bold text-brand-muted hover:text-white shrink-0">💾 Backup</button>
            </div>

            <div id="libraryHubContent" class="max-h-96 overflow-y-auto space-y-3 pr-1"></div>
        </div>
    </div>

    <!-- ========================================== -->
    <!-- MODAL 5: REQUEST A MOVIE / WEB SERIES      -->
    <!-- ========================================== -->
    <div id="requestModal" onclick="if(event.target===this) closeModal('requestModal')" class="hidden fixed inset-0 z-50 overflow-y-auto bg-black/85 backdrop-blur-md flex items-center justify-center p-4">
        <div class="relative w-full max-w-md rounded-3xl bg-brand-card border border-brand-gold/30 p-6 space-y-4 shadow-2xl text-left">
            <div class="flex items-center justify-between">
                <h3 class="text-sm font-bold text-white flex items-center gap-2">
                    <i class="fa-solid fa-paper-plane text-brand-gold"></i>
                    <span>Request Missing Movie / Web Series</span>
                </h3>
                <button onclick="closeModal('requestModal')" class="text-brand-muted hover:text-white"><i class="fa-solid fa-xmark text-sm"></i></button>
            </div>
            <form onsubmit="submitMovieRequest(event)" class="space-y-3 text-xs">
                <div>
                    <label class="block text-brand-muted mb-1">Movie / Series Title *</label>
                    <input type="text" id="reqTitleInput" required placeholder="e.g. Pushpa 2: The Rule or Solo Leveling S2" class="w-full p-2.5 rounded-xl bg-brand-dark border border-white/10 text-white focus:border-brand-gold">
                </div>
                <div class="grid grid-cols-2 gap-2.5">
                    <div>
                        <label class="block text-brand-muted mb-1">Year</label>
                        <input type="text" id="reqYearInput" placeholder="2025" class="w-full p-2.5 rounded-xl bg-brand-dark border border-white/10 text-white focus:border-brand-gold">
                    </div>
                    <div>
                        <label class="block text-brand-muted mb-1">Type</label>
                        <select id="reqTypeInput" class="w-full p-2.5 rounded-xl bg-brand-dark border border-white/10 text-white">
                            <option value="movie">Movie</option>
                            <option value="series">Web Series</option>
                            <option value="anime">Anime</option>
                            <option value="kdrama">K-Drama</option>
                        </select>
                    </div>
                </div>
                <div class="grid grid-cols-2 gap-2.5">
                    <div>
                        <label class="block text-brand-muted mb-1">Audio Language</label>
                        <select id="reqLangInput" class="w-full p-2.5 rounded-xl bg-brand-dark border border-white/10 text-white">
                            <option value="Hindi Dubbed">Hindi Dubbed</option>
                            <option value="Dual Audio">Dual Audio (Hindi+Eng)</option>
                            <option value="English">English</option>
                            <option value="South Hindi">South Hindi Dub</option>
                            <option value="Japanese Sub">Japanese / Anime</option>
                        </select>
                    </div>
                    <div>
                        <label class="block text-brand-muted mb-1">Preferred Resolution</label>
                        <select id="reqQualInput" class="w-full p-2.5 rounded-xl bg-brand-dark border border-white/10 text-white">
                            <option value="1080p">1080p FHD</option>
                            <option value="4K">4K UHD</option>
                            <option value="720p">720p HD</option>
                            <option value="480p">480p / 360p</option>
                        </select>
                    </div>
                </div>
                <div>
                    <label class="block text-brand-muted mb-1">Notes (Season/Episode etc.)</label>
                    <input type="text" id="reqNotesInput" placeholder="Optional details..." class="w-full p-2.5 rounded-xl bg-brand-dark border border-white/10 text-white">
                </div>
                <button type="submit" class="w-full py-2.5 rounded-xl bg-brand-gold text-white font-extrabold text-xs hover:bg-brand-goldDark transition">Submit Request</button>
            </form>
        </div>
    </div>

    <!-- ========================================== -->
    <!-- MODAL 6: REPORT BROKEN LINK / AUDIO ISSUE  -->
    <!-- ========================================== -->
    <div id="reportModal" onclick="if(event.target===this) closeModal('reportModal')" class="hidden fixed inset-0 z-50 overflow-y-auto bg-black/85 backdrop-blur-md flex items-center justify-center p-4">
        <div class="relative w-full max-w-md rounded-3xl bg-brand-card border border-rose-500/30 p-6 space-y-4 shadow-2xl text-left">
            <div class="flex items-center justify-between">
                <h3 class="text-sm font-bold text-white flex items-center gap-2">
                    <i class="fa-solid fa-flag text-rose-400"></i>
                    <span>Report Issue</span>
                </h3>
                <button onclick="closeModal('reportModal')" class="text-brand-muted hover:text-white"><i class="fa-solid fa-xmark text-sm"></i></button>
            </div>
            <form onsubmit="submitBrokenReport(event)" class="space-y-3 text-xs">
                <p id="reportMovieName" class="font-bold text-brand-gold"></p>
                <div>
                    <label class="block text-brand-muted mb-1">Issue Type</label>
                    <select id="reportIssueSelect" class="w-full p-2.5 rounded-xl bg-brand-dark border border-white/10 text-white">
                        <option value="Link not working / 404">Link not working / 404</option>
                        <option value="Wrong episode / wrong movie">Wrong episode / wrong movie</option>
                        <option value="Audio out of sync / missing Hindi">Audio out of sync / missing Hindi</option>
                        <option value="Subtitles missing">Subtitles missing</option>
                        <option value="Video buffering / slow">Video buffering / slow</option>
                    </select>
                </div>
                <div>
                    <label class="block text-brand-muted mb-1">Details</label>
                    <textarea id="reportDetailsInput" rows="2" placeholder="Describe what happened..." class="w-full p-2.5 rounded-xl bg-brand-dark border border-white/10 text-white resize-none"></textarea>
                </div>
                <button type="submit" class="w-full py-2.5 rounded-xl bg-rose-500 text-white font-extrabold text-xs hover:bg-rose-600 transition">Send Report</button>
            </form>
        </div>
    </div>

    <!-- ========================================== -->
    <!-- MODAL 7: HELP, SHORTCUTS, QR, TRAILER, LIGHTBOX, LEGAL, DMCA -->
    <!-- ========================================== -->
    <div id="helpModal" onclick="if(event.target===this) closeModal('helpModal')" class="hidden fixed inset-0 z-50 overflow-y-auto bg-black/85 backdrop-blur-md flex items-center justify-center p-4">
        <div class="relative w-full max-w-lg rounded-3xl bg-brand-card border border-white/10 p-6 space-y-3 shadow-2xl text-left text-xs">
            <div class="flex items-center justify-between">
                <h3 class="text-sm font-bold text-white"><i class="fa-solid fa-circle-question text-brand-gold mr-2"></i>How to Download & Play MKV / 4K</h3>
                <button onclick="closeModal('helpModal')" class="text-brand-muted hover:text-white"><i class="fa-solid fa-xmark text-sm"></i></button>
            </div>
            <div class="space-y-2 text-brand-muted leading-relaxed">
                <p><b class="text-white">1. Best Speed:</b> Use <b>FAST DOWNLOAD (8X)</b> with Chrome, ADM (Android), or IDM (Windows) for multi-socket speed.</p>
                <p><b class="text-white">2. Low Data (144p–360p):</b> Select <b>144p / 240p / 360p</b> inside any movie or episode modal to stream or download in minimal mobile data.</p>
                <p><b class="text-white">3. Dual Audio / MKV on Phone:</b> If browser video has no audio on HEVC/AC3 MKV files, use <b>VLC / MX Player</b> mirror or click <b>TG BOT</b>.</p>
                <p><b class="text-white">4. Render Cold Start:</b> First request after idle may take 10–20 seconds while the cloud streamer wakes up.</p>
            </div>
            <button onclick="closeModal('helpModal')" class="w-full py-2 rounded-xl bg-brand-gold text-white font-bold">Got It</button>
        </div>
    </div>

    <div id="shortcutsModal" onclick="if(event.target===this) closeModal('shortcutsModal')" class="hidden fixed inset-0 z-50 overflow-y-auto bg-black/85 backdrop-blur-md flex items-center justify-center p-4">
        <div class="relative w-full max-w-sm rounded-3xl bg-brand-card border border-white/10 p-6 space-y-3 shadow-2xl text-left text-xs">
            <div class="flex items-center justify-between">
                <h3 class="text-sm font-bold text-white">Keyboard Shortcuts</h3>
                <button onclick="closeModal('shortcutsModal')" class="text-brand-muted hover:text-white"><i class="fa-solid fa-xmark text-sm"></i></button>
            </div>
            <div class="space-y-2">
                <div class="flex justify-between"><span>Focus Search</span><kbd class="px-2 py-0.5 rounded bg-white/10 font-mono text-brand-gold">/</kbd></div>
                <div class="flex justify-between"><span>Surprise Me (Random)</span><kbd class="px-2 py-0.5 rounded bg-white/10 font-mono text-brand-gold">R</kbd></div>
                <div class="flex justify-between"><span>Open My Watchlist Hub</span><kbd class="px-2 py-0.5 rounded bg-white/10 font-mono text-brand-gold">W</kbd></div>
                <div class="flex justify-between"><span>Switch Theme</span><kbd class="px-2 py-0.5 rounded bg-white/10 font-mono text-brand-gold">T</kbd></div>
                <div class="flex justify-between"><span>Shortcuts Help</span><kbd class="px-2 py-0.5 rounded bg-white/10 font-mono text-brand-gold">?</kbd></div>
                <div class="flex justify-between"><span>Close Any Modal</span><kbd class="px-2 py-0.5 rounded bg-white/10 font-mono text-brand-gold">Esc</kbd></div>
            </div>
        </div>
    </div>

    <div id="qrModal" onclick="if(event.target===this) closeModal('qrModal')" class="hidden fixed inset-0 z-50 overflow-y-auto bg-black/85 backdrop-blur-md flex items-center justify-center p-4">
        <div class="relative w-full max-w-xs rounded-3xl bg-brand-card border border-brand-gold/30 p-6 space-y-3 shadow-2xl text-center">
            <div class="flex items-center justify-between">
                <h3 class="text-xs font-bold text-white">Scan on Phone</h3>
                <button onclick="closeModal('qrModal')" class="text-brand-muted hover:text-white"><i class="fa-solid fa-xmark text-sm"></i></button>
            </div>
            <img id="qrCodeImg" src="" alt="QR Code" class="w-48 h-48 mx-auto rounded-xl bg-white p-2">
            <p id="qrLabelText" class="text-[11px] text-brand-muted break-all"></p>
        </div>
    </div>

    <div id="trailerModal" onclick="if(event.target===this) closeModal('trailerModal')" class="hidden fixed inset-0 z-50 overflow-y-auto bg-black/85 backdrop-blur-md flex items-center justify-center p-4">
        <div class="relative w-full max-w-lg rounded-3xl bg-brand-card border border-white/10 p-6 space-y-4 shadow-2xl text-center">
            <div class="flex items-center justify-between">
                <h3 id="trailerModalTitle" class="text-sm font-bold text-white">Official Trailer</h3>
                <button onclick="closeModal('trailerModal')" class="text-brand-muted hover:text-white"><i class="fa-solid fa-xmark text-sm"></i></button>
            </div>
            <p class="text-xs text-brand-muted">Watch the official trailer on YouTube for full HD playback without embed restrictions.</p>
            <a id="trailerYoutubeBtn" href="#" target="_blank" rel="noopener" class="inline-flex items-center justify-center gap-2 w-full py-3 rounded-xl bg-rose-600 hover:bg-rose-700 text-white font-extrabold text-xs transition">
                <i class="fa-brands fa-youtube text-base"></i><span>Open Official Trailer on YouTube</span>
            </a>
        </div>
    </div>

    <div id="posterLightbox" onclick="closeModal('posterLightbox')" class="hidden fixed inset-0 z-[60] bg-black/95 flex items-center justify-center p-4 cursor-zoom-out">
        <img id="lightboxImg" src="" referrerpolicy="no-referrer" alt="Poster Zoom" class="max-h-[90vh] max-w-full rounded-2xl shadow-2xl border border-white/20">
    </div>

    <div id="legalModal" onclick="if(event.target===this) closeModal('legalModal')" class="hidden fixed inset-0 z-50 overflow-y-auto bg-black/85 backdrop-blur-md flex items-center justify-center p-4">
        <div class="relative w-full max-w-lg rounded-3xl bg-brand-card border border-white/10 p-6 space-y-3 shadow-2xl text-left">
            <div class="flex items-center justify-between">
                <h3 class="text-sm font-bold text-white">Rights-Verification System</h3>
                <button onclick="closeModal('legalModal')" class="text-brand-muted hover:text-white"><i class="fa-solid fa-xmark text-sm"></i></button>
            </div>
            <p class="text-xs text-brand-muted leading-relaxed">
                CineVibe operates strictly with authorized content records, open-license public distribution models, and direct high-speed multi-socket delivery channels.
            </p>
            <div class="p-3 rounded-xl bg-white/5 border border-white/5 text-[11px] text-white">
                <p>✔ Real-time metadata integrity checks against TMDB registry</p>
                <p>✔ Expiring tokens and high-speed DC4 session pool routing</p>
            </div>
            <button onclick="closeModal('legalModal')" class="w-full py-2.5 rounded-xl bg-brand-gold text-white font-bold text-xs">Acknowledge</button>
        </div>
    </div>

    <div id="dmcaModal" onclick="if(event.target===this) closeModal('dmcaModal')" class="hidden fixed inset-0 z-50 overflow-y-auto bg-black/85 backdrop-blur-md flex items-center justify-center p-4">
        <div class="relative w-full max-w-lg rounded-3xl bg-brand-card border border-white/10 p-6 space-y-3 shadow-2xl text-left">
            <div class="flex items-center justify-between">
                <h3 class="text-sm font-bold text-white">DMCA Takedown & Copyright Notice</h3>
                <button onclick="closeModal('dmcaModal')" class="text-brand-muted hover:text-white"><i class="fa-solid fa-xmark text-sm"></i></button>
            </div>
            <p class="text-xs text-brand-muted leading-relaxed">
                CineVibe respects intellectual property rights. If you believe your copyrighted work is accessible without authorization, submit your notice to our designated agent.
            </p>
            <div class="p-3 rounded-xl bg-white/5 border border-white/5 text-[11px] font-mono text-brand-gold">
                Email: dmca@cinevibe.internal<br>
                Response SLA: Within 24 hours
            </div>
            <button onclick="closeModal('dmcaModal')" class="w-full py-2.5 rounded-xl bg-white/10 text-white font-bold text-xs hover:bg-white/20">Close Notice</button>
        </div>
    </div>

    <!-- ========================================== -->
    <!-- EMBEDDED CINEVIBE CATALOG DATA & ENGINE    -->
    <!-- ========================================== -->
    <script>
        let MOVIES_CATALOG = {catalog_json};

        // Core UI & Player State
        let selectedMovie = null;
        let selectedSeasonKey = null;
        let selectedEpisodeObj = null;
        let selectedVariantObj = null;
        let activeMirrorMode = 'primary';
        let currentSlide = 0;
        let sliderInterval = null;
        let sliderPaused = false;
        let activeCategory = '';
        let activeQuality = '';
        let selectedYear = null;
        let selectedMonth = null;
        let currentGridItems = [];
        let currentGridRendered = 0;
        const IS_LOW_END_DEVICE = Boolean(
            (navigator.hardwareConcurrency && navigator.hardwareConcurrency <= 4) ||
            (navigator.deviceMemory && navigator.deviceMemory <= 4) ||
            (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches)
        );
        const savedLitePref = localStorage.getItem('cinevibe_lite_mode');
        let liteMode = savedLitePref === null ? IS_LOW_END_DEVICE : (savedLitePref === '1');
        if (liteMode) document.body.classList.add('lite-mode');
        const GRID_PAGE_SIZE = liteMode ? 32 : 48;
        let searchDebounceTimer = null;
        let remoteSearchAbort = null;
        let titleFilesAbort = null;
        let toastTimer = null;
        let toastUndoFn = null;
        let deferredPwaPrompt = null;

        // Pro Discovery Facet Filters & View Preferences
        let facetFilters = {{ lang: '', genre: '', ott: '', format: '', size: '', alpha: '' }};
        let sortOrder = 'default';
        let dualAudioOnly = false;
        let noCamOnly = false;
        let dataSaverMode = localStorage.getItem('cinevibe_data_saver') === '1';
        let familySafeMode = localStorage.getItem('cinevibe_family_safe') === '1';
        let viewMode = localStorage.getItem('cinevibe_view_mode') || 'grid';
        let gridDensity = parseInt(localStorage.getItem('cinevibe_grid_density') || '5', 10);
        let activeTheme = localStorage.getItem('cinevibe_theme') || 'default';

        // Personal Hub LocalStorage Stores
        function loadStore(key, fallback) {{
            try {{
                const v = localStorage.getItem(key);
                return v ? JSON.parse(v) : fallback;
            }} catch (e) {{ return fallback; }}
        }}
        function saveStore(key, val) {{
            try {{ localStorage.setItem(key, JSON.stringify(val)); }} catch (e) {{}}
        }}

        let userWatchlist = loadStore('cinevibe_watchlist', []);
        let userWatched = loadStore('cinevibe_watched', {{}});
        let userContinue = loadStore('cinevibe_continue', []);
        let userDownloads = loadStore('cinevibe_downloads', []);
        let userRatings = loadStore('cinevibe_ratings', {{}});
        let userNotes = loadStore('cinevibe_notes', {{}});
        let userRequests = loadStore('cinevibe_requests', []);
        let recentSearches = loadStore('cinevibe_recent_searches', []);
        let userProfile = loadStore('cinevibe_profile', {{ avatar: 'smiley', customUrl: '' }});

        function renderProfileAvatar() {{
            const btn = document.getElementById('headerProfileBtn');
            if (!btn) return;
            const customUrl = (userProfile && userProfile.customUrl) ? String(userProfile.customUrl).trim() : '';
            const preset = (userProfile && userProfile.avatar) || 'smiley';
            const presetMap = {{
                smiley: {{ bg: '#E50914', color: '#FFFFFF', icon: 'fa-regular fa-face-smile' }},
                crown: {{ bg: '#F59E0B', color: '#000000', icon: 'fa-solid fa-crown' }},
                bolt: {{ bg: '#0EA5E9', color: '#FFFFFF', icon: 'fa-solid fa-bolt' }},
                film: {{ bg: '#059669', color: '#FFFFFF', icon: 'fa-solid fa-film' }},
                dragon: {{ bg: '#9333EA', color: '#FFFFFF', icon: 'fa-solid fa-dragon' }}
            }};
            const cfg = presetMap[preset] || presetMap.smiley;
            btn.style.backgroundColor = cfg.bg;
            btn.style.color = cfg.color;
            if (customUrl && /^https?:\\/\\//i.test(customUrl)) {{
                btn.innerHTML = `<img src="${{escapeAttr(customUrl)}}" alt="Profile" referrerpolicy="no-referrer" onerror="this.remove();" class="w-full h-full object-cover">`;
            }} else {{
                btn.innerHTML = `<i class="${{cfg.icon}} text-sm"></i>`;
            }}
            document.querySelectorAll('.prof-preset').forEach(p => {{
                const act = !customUrl && p.dataset.avatar === preset;
                p.style.borderColor = act ? '#FFFFFF' : 'transparent';
            }});
            const inp = document.getElementById('profileCustomUrlInput');
            if (inp && document.activeElement !== inp) inp.value = customUrl;
        }}

        function selectProfilePreset(name) {{
            userProfile = {{ avatar: name, customUrl: '' }};
            saveStore('cinevibe_profile', userProfile);
            const inp = document.getElementById('profileCustomUrlInput');
            if (inp) inp.value = '';
            renderProfileAvatar();
            showToast('Profile avatar locked!');
        }}

        const DEFAULT_BOT_URL = 'https://gave-charming-understood-inclusion.trycloudflare.com';
        const CINEVIBE_CONFIG_ENDPOINT = 'https://cinevibe-config.dhruvitsarvaiya2003.workers.dev/backend';
        const _urlApiOverride = new URLSearchParams(window.location.search).get('api') || new URLSearchParams(window.location.search).get('bot');
        let savedBotUrl = ((_urlApiOverride && /^https?:\\/\\//i.test(_urlApiOverride.trim())) ? _urlApiOverride.trim() : (localStorage.getItem('cinevibe_bot_url') || '')).trim().replace(/\\/+$/, '');
        if (!savedBotUrl || savedBotUrl.includes('127.0.0.1') || savedBotUrl.includes('localhost') || savedBotUrl.includes('.onrender.com')) {{
            savedBotUrl = DEFAULT_BOT_URL;
        }}
        localStorage.setItem('cinevibe_bot_url', savedBotUrl);
        let botBaseUrl = savedBotUrl;
        let geminiApiKey = localStorage.getItem('cinevibe_gemini_key') || '';

        async function refreshDynamicBackendUrl() {{
            if (_urlApiOverride) return;
            try {{
                const resp = await fetch(CINEVIBE_CONFIG_ENDPOINT, {{ cache: 'no-store' }});
                if (!resp.ok) return;
                const data = await resp.json();
                const remoteUrl = String((data && data.url) || '').trim().replace(/\\/+$/, '');
                if (/^https?:\\/\\//i.test(remoteUrl) && remoteUrl !== botBaseUrl) {{
                    botBaseUrl = remoteUrl;
                    localStorage.setItem('cinevibe_bot_url', botBaseUrl);
                    const inp = document.getElementById('botBaseUrlInput');
                    if (inp) inp.value = botBaseUrl;
                    checkConnectionHint();
                    autoSyncLiveCatalog();
                    checkStreamerHealth(false);
                }}
            }} catch (e) {{}}
        }}

        function escapeHtml(str) {{
            return String(str ?? '')
                .replace(/&/g, '&amp;')
                .replace(/</g, '&lt;')
                .replace(/>/g, '&gt;')
                .replace(/"/g, '&quot;')
                .replace(/'/g, '&#39;');
        }}

        function escapeAttr(str) {{
            return escapeHtml(str).replace(/`/g, '&#96;');
        }}

        function svgPosterUrl(title, year, quality) {{
            const rawTitle = String(title || 'CineVibe').replace(/[\\uD800-\\uDBFF](?![\\uDC00-\\uDFFF])|(?<![\\uD800-\\uDBFF])[\\uDC00-\\uDFFF]/g, '');
            const chars = Array.from(rawTitle);
            const shortTitle = chars.length > 22 ? chars.slice(0, 20).join('') + '...' : rawTitle;
            const safeTitle = escapeHtml(shortTitle);
            const safeSub = escapeHtml(`${{year || 'CineVibe'}} • ${{quality || 'HD'}}`);
            const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="300" height="450" viewBox="0 0 300 450"><rect width="300" height="450" fill="#181818"/><rect x="12" y="12" width="276" height="426" fill="none" stroke="#E50914" stroke-width="1.5" opacity="0.45" rx="10"/><circle cx="150" cy="160" r="36" fill="#E50914" opacity="0.2"/><path d="M142 145 L164 160 L142 175 Z" fill="#E50914"/><text x="150" y="240" font-family="sans-serif" font-weight="800" font-size="18" fill="#FFFFFF" text-anchor="middle">${{safeTitle}}</text><text x="150" y="270" font-family="sans-serif" font-weight="600" font-size="13" fill="#E50914" text-anchor="middle">${{safeSub}}</text><text x="150" y="385" font-family="sans-serif" font-weight="700" font-size="11" fill="#B3B3B3" text-anchor="middle">CINEVIBE NETFLIX</text></svg>`;
            return 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
        }}

        // Parse size string like "2.65 GB" or "341.69 MB" into MB
        function parseSizeMb(m) {{
            if (m && typeof m.file_size === 'number' && m.file_size > 0) return m.file_size / (1024 * 1024);
            const txt = String((m && (m.file_size_human || m.s)) || '');
            const match = txt.match(/([0-9]+(?:\\.[0-9]+)?)\\s*(GB|GiB|MB|MiB|KB)/i);
            if (!match) return 1000;
            const val = parseFloat(match[1]);
            const unit = match[2].toUpperCase();
            if (unit.startsWith('G')) return val * 1024;
            if (unit.startsWith('K')) return val / 1024;
            return val;
        }}

        // Parse MediaInfo technical metadata from filename
        function parseMediaTechInfo(fn, sizeHuman) {{
            const s = String(fn || '');
            const codec = /x265|hevc/i.test(s) ? 'x265 HEVC' : /av1/i.test(s) ? 'AV1' : /x264|h\\.?264|avc/i.test(s) ? 'H.264 / x264' : 'MP4 / MKV';
            const depth = /10\\s*bit/i.test(s) ? '10-Bit HDR' : '8-Bit';
            const audio = /atmos/i.test(s) ? 'Dolby Atmos' : /ddp\\s*5|dd5/i.test(s) ? 'DDP 5.1' : /aac/i.test(s) ? 'AAC Stereo' : 'Multi-Audio';
            const source = /bluray|brrip/i.test(s) ? 'BluRay' : /web[- ]?dl/i.test(s) ? 'WEB-DL' : /webrip/i.test(s) ? 'WEBRip' : /hdrip/i.test(s) ? 'HDRip' : /predvd|hdtc|cam/i.test(s) ? 'Theater Print' : 'Digital HD';
            const subs = /esub|sub/i.test(s) ? 'ESub Included' : 'Standard';
            const isDual = /dual|multi|hindi.*english|english.*hindi/i.test(s);
            const mb = parseSizeMb({{ file_size_human: sizeHuman }});
            const sec5g = Math.max(1, Math.round(mb / 12)); // ~12 MB/s (100 Mbps)
            const eta = sec5g < 60 ? `~${{sec5g}}s (5G)` : `~${{Math.round(sec5g / 60)}}m (5G)`;
            return {{ codec, depth, audio, source, subs, isDual, eta, mb }};
        }}

        function getSearchHaystack(m) {{
            return `${{m.title || ''}} ${{m.file_name || ''}} ${{m.overview || ''}} ${{(m.genres || []).join(' ')}} ${{(m.languages || []).join(' ')}} ${{m.director || ''}} ${{(m.cast || []).join(' ')}}`.toLowerCase();
        }}

        function renderYearPills() {{
            const container = document.getElementById('yearPillsContainer');
            if (!container) return;
            const yearsSet = new Set();
            MOVIES_CATALOG.forEach(m => {{
                const y = parseInt(m.year, 10);
                if (!isNaN(y) && y > 1900) yearsSet.add(y);
            }});
            const years = Array.from(yearsSet).sort((a, b) => b - a);
            let html = `<span class="text-brand-muted font-semibold shrink-0 text-[11px]">Year:</span>`;
            html += `<button onclick="filterByYear(null)" id="yearPillAll" class="px-2.5 py-1 rounded-lg ${{selectedYear === null ? 'bg-brand-gold text-white font-bold' : 'bg-white/5 hover:bg-white/10 text-white font-semibold'}} shrink-0 year-pill">All Years</button>`;
            years.forEach(y => {{
                const isActive = Number(selectedYear) === y;
                html += `<button onclick="filterByYear(${{y}})" id="yearPill${{y}}" class="px-2.5 py-1 rounded-lg ${{isActive ? 'bg-brand-gold text-white font-bold' : 'bg-white/5 hover:bg-white/10 text-white font-semibold'}} shrink-0 year-pill">${{y}}</button>`;
            }});
            container.innerHTML = html;
        }}

        function renderAzIndexBar() {{
            const bar = document.getElementById('azIndexBar');
            if (!bar) return;
            const letters = ['', '#', ...'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('')];
            bar.innerHTML = `<span class="text-brand-muted font-semibold shrink-0 mr-1">A-Z:</span>` + letters.map(ch => {{
                const label = ch === '' ? 'All' : ch;
                const isAct = facetFilters.alpha === ch;
                return `<button onclick="setAlphaFilter('${{ch}}')" class="px-2 py-0.5 rounded ${{isAct ? 'bg-brand-gold text-white font-bold' : 'bg-white/5 hover:bg-white/15 text-gray-300'}} shrink-0 transition">${{label}}</button>`;
            }}).join('');
        }}

        function isValidCatalogEntry(m) {{
            if (!m || !m.title) return false;
            const t = String(m.title || '');
            const fn = String(m.file_name || '');
            if (/\\b\\d+\\s*(?:s|sec|secs|m|min|mins)\\s+from\\s+\\d+:\\d+/i.test(t) || /\\b\\d+\\s*(?:s|sec|secs|m|min|mins)\\s+from\\s+\\d+:\\d+/i.test(fn)) return false;
            if (/\\bsample\\b/i.test(fn)) return false;
            return true;
        }}

        // Auto-Sync Dynamic Catalog from Bot API or updated JSON
        async function autoSyncLiveCatalog() {{
            try {{
                let res = null;
                try {{
                    const controller = new AbortController();
                    const timer = setTimeout(() => controller.abort(), 7000);
                    res = await fetch(`${{botBaseUrl}}/api/catalog`, {{ signal: controller.signal }});
                    clearTimeout(timer);
                }} catch (e) {{}}
                if (!res || !res.ok) {{
                    res = await fetch('/catalog.json?v=' + Date.now());
                }}
                if (res && res.ok) {{
                    const data = await res.json();
                    if (Array.isArray(data) && data.length > 0) {{
                        const localById = new Map(MOVIES_CATALOG.map(m => [m.id, m]));
                        const cleaned = data.filter(isValidCatalogEntry).map(remote => {{
                            const local = localById.get(remote.id);
                            const remoteHasHttpPoster = typeof remote.poster_url === 'string' && remote.poster_url.startsWith('http');
                            const remoteHasHttpBg = typeof remote.backdrop_url === 'string' && remote.backdrop_url.startsWith('http');
                            if (!local) {{
                                return {{
                                    ...remote,
                                    featured: Boolean(remote.featured && remoteHasHttpPoster)
                                }};
                            }}
                            const hasRemoteSeasons = remote.seasons && Object.keys(remote.seasons).length > 0;
                            const hasRemoteVariants = Array.isArray(remote.variants) && remote.variants.length > 1;
                            return {{
                                ...remote,
                                title: remoteHasHttpPoster ? (remote.title || local.title) : (local.title || remote.title),
                                overview: remoteHasHttpPoster ? (remote.overview || local.overview) : (local.overview || remote.overview),
                                poster_url: remoteHasHttpPoster ? remote.poster_url : (local.poster_url || remote.poster_url),
                                backdrop_url: remoteHasHttpBg ? remote.backdrop_url : (local.backdrop_url || remote.backdrop_url),
                                featured: Boolean((local.featured || remote.featured) && (remoteHasHttpPoster || (local.poster_url || '').startsWith('http'))),
                                seasons: hasRemoteSeasons ? remote.seasons : local.seasons,
                                variants: hasRemoteVariants ? remote.variants : (local.variants || remote.variants),
                                resolutions: (Array.isArray(remote.resolutions) && remote.resolutions.length > 1) ? remote.resolutions : (local.resolutions || remote.resolutions),
                                file_id: (!hasRemoteSeasons && local.seasons && local.file_id) ? local.file_id : (remote.file_id || local.file_id),
                                file_name: (!hasRemoteSeasons && local.seasons && local.file_name) ? local.file_name : (remote.file_name || local.file_name),
                                category: local.category || remote.category,
                                type: local.type || remote.type
                            }};
                        }});
                        // Keep real-poster titles ahead of SVG-only fallback titles so shelves & slider stay crisp
                        const withPoster = cleaned.filter(x => typeof x.poster_url === 'string' && x.poster_url.startsWith('http'));
                        const withoutPoster = cleaned.filter(x => !(typeof x.poster_url === 'string' && x.poster_url.startsWith('http')));
                        if (withPoster.length > 0) {{
                            MOVIES_CATALOG = [...withPoster, ...withoutPoster];
                            renderYearPills();
                            initSlider();
                            renderSections();
                            const curQ = document.getElementById('searchInput')?.value?.trim();
                            if (curQ) handleSearch(curQ);
                            else if (hasAnyFilterActive()) applyBrowseFilters(false);
                        }}
                    }}
                }}
            }} catch (err) {{}}
        }}

        let FULL_DB_INDEX = [];
        let LIVE_SEARCH_CACHE = new Map();
        let TITLE_FILES_CACHE = new Map();
        let isDbIndexLoaded = false;
        async function loadFullDatabaseIndex() {{
            try {{
                const res = await fetch('/db_index.json?v=' + Date.now());
                if (res && res.ok) {{
                    FULL_DB_INDEX = await res.json();
                    isDbIndexLoaded = true;
                    const banner = document.getElementById('liveStatsBanner');
                    if (banner) banner.innerText = `${{FULL_DB_INDEX.length.toLocaleString()}}+ Grouped Titles • 86,164+ Cloud Files • Episode-Wise Web Series • 144p–4K Streams`;
                    const curQ = document.getElementById('searchInput')?.value?.trim();
                    if (curQ) handleSearch(curQ);
                    else if (hasAnyFilterActive()) applyBrowseFilters(false);
                }}
            }} catch (err) {{}}
        }}

        // Initialize App
        document.addEventListener('DOMContentLoaded', () => {{
            document.getElementById('botBaseUrlInput').value = botBaseUrl;
            document.getElementById('geminiApiKeyInput').value = geminiApiKey;

            applyTheme(activeTheme, false);
            renderProfileAvatar();
            syncLiteModeUI();
            updateWatchlistBadge();
            renderRecentSearches();
            renderAzIndexBar();
            syncToggleButtonsUI();
            applyGridLayoutClasses();
            checkConnectionHint();

            const urlParams = new URLSearchParams(window.location.search);
            if (urlParams.get('utm') || urlParams.get('explore') || urlParams.get('movie') || urlParams.get('cat') || urlParams.get('q') || window.location.hash) {{
                enterMainPlatform();
            }}

            window.addEventListener('beforeinstallprompt', (e) => {{
                e.preventDefault();
                deferredPwaPrompt = e;
                document.getElementById('pwaInstallBtn')?.classList.remove('hidden');
            }});

            let scrollTicking = false;
            let scrollTopVisible = false;
            window.addEventListener('scroll', () => {{
                if (scrollTicking) return;
                scrollTicking = true;
                requestAnimationFrame(() => {{
                    scrollTicking = false;
                    const shouldShow = window.scrollY > 500;
                    if (shouldShow !== scrollTopVisible) {{
                        scrollTopVisible = shouldShow;
                        const btn = document.getElementById('scrollTopBtn');
                        if (btn) btn.classList.toggle('hidden', !shouldShow);
                    }}
                }});
            }}, {{ passive: true }});

            document.addEventListener('click', (e) => {{
                const wrap = document.getElementById('searchAutocomplete');
                const inp = document.getElementById('searchInput');
                if (wrap && !wrap.contains(e.target) && e.target !== inp) {{
                    hideSearchAutocomplete();
                }}
            }});

            // Global Keyboard Shortcuts
            document.addEventListener('keydown', (e) => {{
                const tag = (e.target && e.target.tagName) || '';
                const isTyping = tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT';
                if (e.key === 'Escape') {{
                    ['movieDetailsModal', 'aiModal', 'settingsModal', 'libraryHubModal', 'requestModal', 'reportModal', 'helpModal', 'shortcutsModal', 'qrModal', 'trailerModal', 'posterLightbox', 'legalModal', 'dmcaModal'].forEach(closeModal);
                    hideSearchAutocomplete();
                    return;
                }}
                if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {{
                    e.preventDefault();
                    enterMainPlatform();
                    document.getElementById('searchInput').focus();
                    return;
                }}
                if (isTyping) return;
                if (e.key === '/') {{
                    e.preventDefault();
                    enterMainPlatform();
                    document.getElementById('searchInput').focus();
                }} else if (e.key === '?') {{
                    openModal('shortcutsModal');
                }} else if (e.key.toLowerCase() === 'r') {{
                    surpriseMe();
                }} else if (e.key.toLowerCase() === 'w') {{
                    openLibraryHub('watchlist');
                }} else if (e.key.toLowerCase() === 't') {{
                    cycleTheme();
                }}
            }});

            if ('serviceWorker' in navigator) {{
                navigator.serviceWorker.register('/sw.js').catch(() => {{}});
            }}

            renderYearPills();
            initSlider();
            renderSections();
            autoSyncLiveCatalog();
            loadFullDatabaseIndex();
            checkStreamerHealth(false);
            refreshDynamicBackendUrl();

            // Handle deep-link URL params (?cat=..., ?q=..., ?movie=...)
            if (urlParams.get('cat')) setCategory(urlParams.get('cat'));
            if (urlParams.get('q')) {{
                document.getElementById('searchInput').value = urlParams.get('q');
                handleSearch(urlParams.get('q'));
            }}
            if (urlParams.get('movie')) {{
                setTimeout(() => openMovieDetails(urlParams.get('movie')), 200);
            }}
        }});

        function triggerPwaInstall() {{
            if (!deferredPwaPrompt) return;
            deferredPwaPrompt.prompt();
            deferredPwaPrompt.userChoice.finally(() => {{
                deferredPwaPrompt = null;
                document.getElementById('pwaInstallBtn')?.classList.add('hidden');
            }});
        }}

        function checkConnectionHint() {{
            try {{
                const conn = navigator.connection || navigator.mozConnection || navigator.webkitConnection;
                if (conn && (conn.saveData || ['slow-2g', '2g', '3g'].includes(conn.effectiveType))) {{
                    const badge = document.getElementById('networkHintBadge');
                    if (badge) {{
                        badge.innerText = '📶 Slow network? Tap for 360p Data Saver';
                        badge.classList.remove('hidden');
                    }}
                }}
            }} catch (e) {{}}
        }}

        async function checkStreamerHealth(manual = false) {{
            const dot = document.getElementById('headerPingDot');
            const txt = document.getElementById('headerPingText');
            const t0 = performance.now();
            try {{
                const ctrl = new AbortController();
                const t = setTimeout(() => ctrl.abort(), 7000);
                const res = await fetch(`${{botBaseUrl}}/api/catalog`, {{ method: 'HEAD', signal: ctrl.signal }});
                clearTimeout(t);
                const ms = Math.round(performance.now() - t0);
                if (res.ok) {{
                    if (dot) dot.className = 'w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse';
                    if (txt) txt.innerText = `${{ms}}ms`;
                    if (manual) showToast(`Cloud Streamer Online (${{ms}}ms)`);
                }} else {{
                    if (dot) dot.className = 'w-1.5 h-1.5 rounded-full bg-amber-400';
                    if (txt) txt.innerText = 'Waking';
                    if (manual) showToast(`Streamer waking up (HTTP ${{res.status}})`, true);
                }}
            }} catch (e) {{
                if (dot) dot.className = 'w-1.5 h-1.5 rounded-full bg-rose-400';
                if (txt) txt.innerText = 'Sleep';
                if (manual) showToast('Cloud streamer is sleeping or unreachable.', true);
            }}
        }}

        function syncLiteModeUI() {{
            document.body.classList.toggle('lite-mode', liteMode);
            const btn = document.getElementById('liteModeToggleBtn');
            if (btn) {{
                btn.innerText = liteMode ? 'ON (Smooth)' : 'OFF (Effects)';
                btn.className = liteMode
                    ? 'px-3 py-1 rounded-lg bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 font-bold text-[11px] shrink-0'
                    : 'px-3 py-1 rounded-lg bg-white/10 text-white font-bold text-[11px] shrink-0';
            }}
        }}

        function toggleLiteMode() {{
            liteMode = !liteMode;
            localStorage.setItem('cinevibe_lite_mode', liteMode ? '1' : '0');
            syncLiteModeUI();
            showToast(liteMode ? 'Smooth Lite Mode ON (Zero blur for 60fps scroll)' : 'Full Glass Effects ON');
        }}

        function applyTheme(name, notify = true) {{
            const resolved = (!name || name === 'crimson' || name === 'netflix') ? 'default' : name;
            activeTheme = resolved;
            document.body.classList.remove('theme-oled', 'theme-midnight', 'theme-gold');
            if (activeTheme !== 'default') document.body.classList.add(`theme-${{activeTheme}}`);
            localStorage.setItem('cinevibe_theme', activeTheme);
            if (notify) showToast(`Theme switched to ${{activeTheme === 'default' ? 'NETFLIX' : activeTheme.toUpperCase()}}`);
        }}

        function cycleTheme() {{
            const order = ['default', 'oled', 'gold', 'midnight'];
            const next = order[(order.indexOf(activeTheme) + 1) % order.length];
            applyTheme(next, true);
        }}

        function enterMainPlatform() {{
            document.getElementById('landingPage').classList.add('hidden');
            document.getElementById('mainPlatform').classList.remove('hidden');
            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}

        function enterLandingPage() {{
            document.getElementById('mainPlatform').classList.add('hidden');
            document.getElementById('landingPage').classList.remove('hidden');
            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}

        function getFeaturedPool() {{
            let featured = MOVIES_CATALOG.filter(m => m.featured && typeof m.poster_url === 'string' && m.poster_url.startsWith('http'));
            if (featured.length === 0) featured = MOVIES_CATALOG.filter(m => typeof m.poster_url === 'string' && m.poster_url.startsWith('http')).slice(0, 8);
            if (featured.length === 0) featured = MOVIES_CATALOG.slice(0, 8);
            return featured;
        }}

        // Slider Setup
        function initSlider() {{
            const featured = getFeaturedPool();
            if (featured.length === 0) return;

            updateSliderContent(0);

            const dots = document.getElementById('sliderDots');
            dots.innerHTML = featured.map((_, i) => `
                <button onclick="goToSlide(${{i}})" aria-label="Slide ${{i + 1}}" class="w-2 h-2 rounded-full transition-all ${{i === 0 ? 'w-6 bg-brand-gold' : 'bg-white/40'}}"></button>
            `).join('');

            if (sliderInterval) clearInterval(sliderInterval);
            if (!sliderPaused) sliderInterval = setInterval(nextSlide, 6000);
        }}

        function updateSliderContent(index) {{
            const featured = getFeaturedPool();
            if (!featured[index]) index = 0;
            if (!featured[index]) return;
            const m = featured[index];
            currentSlide = index;

            const bgUrl = m.backdrop_url || m.poster_url || svgPosterUrl(m.title, m.year, m.quality);
            document.getElementById('sliderBackground').style.backgroundImage = `url("${{bgUrl.replace(/"/g, '%22')}}")`;
            document.getElementById('sliderTitle').innerText = m.title || 'Featured Cinema';
            document.getElementById('sliderDesc').innerText = m.overview || '';
            document.getElementById('sliderQuality').innerText = m.quality || '1080p FHD';
            document.getElementById('sliderRatingVal').innerText = m.rating ?? '8.0';
            document.getElementById('sliderBadge').innerText = Number(m.year) >= 2024 ? 'LATEST RELEASE' : 'TRENDING NOW';

            const dots = document.getElementById('sliderDots').children;
            for (let i = 0; i < dots.length; i++) {{
                dots[i].className = i === index 
                    ? 'w-6 h-2 rounded-full bg-brand-gold transition-all' 
                    : 'w-2 h-2 rounded-full bg-white/40 hover:bg-white/70 transition-all';
            }}
        }}

        function nextSlide() {{
            const featured = getFeaturedPool();
            if (featured.length === 0) return;
            updateSliderContent((currentSlide + 1) % featured.length);
        }}

        function prevSlide() {{
            const featured = getFeaturedPool();
            if (featured.length === 0) return;
            updateSliderContent((currentSlide - 1 + featured.length) % featured.length);
        }}

        function toggleSliderPause() {{
            sliderPaused = !sliderPaused;
            const btn = document.getElementById('sliderPauseBtn');
            if (sliderPaused) {{
                if (sliderInterval) clearInterval(sliderInterval);
                if (btn) btn.innerHTML = '<i class="fa-solid fa-play"></i>';
                showToast('Hero slider paused');
            }} else {{
                if (sliderInterval) clearInterval(sliderInterval);
                sliderInterval = setInterval(nextSlide, 6000);
                if (btn) btn.innerHTML = '<i class="fa-solid fa-pause"></i>';
                showToast('Hero slider resumed');
            }}
        }}

        function goToSlide(index) {{
            updateSliderContent(index);
            if (sliderInterval) clearInterval(sliderInterval);
            if (!sliderPaused) sliderInterval = setInterval(nextSlide, 6000);
        }}

        function openSliderMovie() {{
            const featured = getFeaturedPool();
            if (featured[currentSlide]) openMovieDetails(featured[currentSlide].id);
        }}

        function surpriseMe() {{
            enterMainPlatform();
            const pool = currentGridItems.length > 0 ? currentGridItems : MOVIES_CATALOG;
            if (!pool.length) return;
            const pick = pool[Math.floor(Math.random() * pool.length)];
            showToast(`Lucky Pick: ${{pick.title}}!`);
            openMovieDetails(pick.id);
        }}

        // Homepage Movie & Series Sections (Netflix Top 10 + Strictly Separated Rows)
        function renderSections() {{
            const container = document.getElementById('sectionsContainer');
            let html = '';

            // 1. Continue Watching Shelf
            if (userContinue.length > 0) {{
                html += renderShelfHtml('Continue Watching for You', userContinue.slice(0, 12), "openLibraryHub('continue')", true);
            }}

            // 2. My List Shelf
            if (userWatchlist.length > 0) {{
                html += renderShelfHtml('My List', userWatchlist.slice(0, 12), "openLibraryHub('watchlist')");
            }}

            // 3. Signature Netflix Top 10 in India Today (Numbered Row)
            const top10Pool = MOVIES_CATALOG.filter(m => !familySafeMode || !isAdultRisk(m))
                .slice().sort((a, b) => (parseFloat(b.rating || 0) - parseFloat(a.rating || 0))).slice(0, 10);
            if (top10Pool.length > 0) {{
                html += renderTop10ShelfHtml('🇮🇳 Top 10 Movies & Series in India Today', top10Pool);
            }}

            const sections = {{
                "latest": {{ title: "New on CineVibe", filter: m => Number(m.year) >= 2024 }},
                "movies": {{ title: "Trending Blockbuster Movies (144p–4K)", filter: m => matchesCategory(m, 'movies') }},
                "series": {{ title: "Binge-Worthy Web Series", filter: m => m.category === 'series' }},
                "anime": {{ title: "Top Anime & Action", filter: m => m.category === 'anime' }},
                "kdrama": {{ title: "Popular K-Dramas", filter: m => m.category === 'kdrama' }},
                "top_rated": {{ title: "Critically Acclaimed 8.0+ Gems", filter: m => Number(m.rating) >= 8.0 }},
                "mini_size": {{ title: "Data Saver (<600 MB) Quick Watch", filter: m => parseSizeMb(m) <= 600 }},
                "4k": {{ title: "4K Ultra HD & HDR", filter: m => matchesCategory(m, '4k') }},
                "bollywood": {{ title: "Indian Cinema & Bollywood", filter: m => matchesCategory(m, 'bollywood') }},
                "hollywood": {{ title: "Hollywood Hits", filter: m => matchesCategory(m, 'hollywood') }},
                "south": {{ title: "South Indian Action", filter: m => matchesCategory(m, 'south') }}
            }};

            for (const [key, sec] of Object.entries(sections)) {{
                const list = MOVIES_CATALOG.filter(m => (!familySafeMode || !isAdultRisk(m)) && sec.filter(m));
                if (list.length === 0) continue;
                const action = (key === 'top_rated' || key === 'mini_size')
                    ? (key === 'top_rated' ? "setSortOrder('rating_desc');setCategory('all_catalog')" : "setFacetFilter('size','lt800')")
                    : `setCategory('${{key}}')`;
                html += renderShelfHtml(sec.title, list, action);
            }}
            container.innerHTML = html;
        }}

        function renderTop10ShelfHtml(title, list) {{
            return `
                <div class="shelf-row space-y-3">
                    <div class="flex items-center justify-between">
                        <h3 class="text-base sm:text-xl font-extrabold text-white tracking-wide flex items-center gap-2">
                            <span class="px-1.5 py-0.5 rounded bg-[#E50914] text-white text-[10px] font-black">TOP 10</span>
                            <span>${{title}}</span>
                        </h3>
                        <button onclick="setSortOrder('rating_desc');setCategory('all_catalog')" class="text-xs text-[#E50914] hover:underline font-bold">Explore All →</button>
                    </div>
                    <div class="shelf-track flex gap-4 sm:gap-6 overflow-x-auto no-scrollbar pb-3 pt-1 pl-2">
                        ${{list.map((m, i) => `
                            <div class="flex items-end shrink-0 cursor-pointer group" onclick="openMovieDetails('${{escapeAttr(m.id)}}')">
                                <svg viewBox="0 0 95 130" class="w-12 sm:w-16 h-32 sm:h-40 shrink-0 -mr-4 sm:-mr-5 z-0 pointer-events-none">
                                    <text x="4" y="122" class="top10-rank-svg">${{i + 1}}</text>
                                </svg>
                                <div class="relative z-10">${{createMovieCard(m, false)}}</div>
                            </div>
                        `).join('')}}
                    </div>
                </div>
            `;
        }}

        function renderShelfHtml(title, list, onclickCode, showProgressBar = false) {{
            const shelfCap = liteMode ? 12 : 16;
            const visibleList = list.slice(0, shelfCap);
            return `
                <div class="shelf-row space-y-3">
                    <div class="flex items-center justify-between">
                        <h3 class="text-base sm:text-xl font-bold text-white tracking-wide">${{title}}</h3>
                        <button onclick="${{onclickCode}}" class="text-xs text-[#E50914] hover:underline font-bold">View All (${{list.length}}) →</button>
                    </div>
                    <div class="shelf-track flex gap-3.5 sm:gap-4 overflow-x-auto no-scrollbar pb-3 pt-1">
                        ${{visibleList.map(m => createMovieCard(m, false, showProgressBar)).join('')}}
                    </div>
                </div>
            `;
        }}

        function isAdultRisk(m) {{
            const txt = getSearchHaystack(m);
            return /18\\+|adult|uncut\\s*hot|erotic|ullu/.test(txt);
        }}

        function handleImageError(img) {{
            if (!img) return;
            const cur = String(img.src || '');
            if (cur.includes('images.weserv.nl/?url=') && !img.dataset.triedDirect) {{
                img.dataset.triedDirect = '1';
                const rawPath = cur.split('images.weserv.nl/?url=')[1];
                if (rawPath) {{
                    img.src = rawPath.startsWith('http') ? rawPath : ('https://' + rawPath);
                    return;
                }}
            }}
            img.onerror = null;
            const title = img.dataset.title || img.alt || 'CineVibe';
            const year = img.dataset.year || 'CineVibe';
            const quality = img.dataset.quality || 'HD';
            img.src = svgPosterUrl(title, year, quality);
        }}

        function createMovieCard(m, allowListMode = true, showProgressBar = false) {{
            const qualityStr = String(m.quality || '1080p');
            const badgeText = qualityStr.includes('4K') ? '4K UHD' : qualityStr.includes('1440p') ? '2K' : qualityStr.includes('1080p') ? '1080p' : qualityStr.includes('720p') ? '720p' : qualityStr.split(' ')[0];
            const firstLang = Array.isArray(m.languages) && m.languages.length ? m.languages[0] : (m.category ? m.category.toUpperCase() : 'Cinema');
            const posterSrc = m.poster_url || svgPosterUrl(m.title, m.year, qualityStr);
            const isSeries = Boolean(m.tv || m.seasons || m.type === 'series' || m.type === 'kdrama' || m.type === 'anime' || ['series', 'kdrama', 'anime'].includes(m.category));
            const epCount = m.ep_count || (m.seasons ? Object.values(m.seasons).reduce((a, b) => a + b.length, 0) : 0);
            const tech = parseMediaTechInfo(m.file_name, m.file_size_human);
            const inWl = userWatchlist.some(w => w.id === m.id);
            const isWatched = Boolean(userWatched[m.id]);

            if (allowListMode && viewMode === 'list') {{
                return `
                    <div class="col-span-full card-surface rounded-xl border border-white/10 hover:border-[#E50914]/60 p-3 flex items-center gap-3.5 cursor-pointer" onclick="openMovieDetails('${{escapeAttr(m.id)}}')">
                        <img src="${{escapeAttr(posterSrc)}}" referrerpolicy="no-referrer" alt="${{escapeAttr(m.title)}}" data-title="${{escapeAttr(m.title)}}" data-year="${{escapeAttr(m.year)}}" data-quality="${{escapeAttr(badgeText)}}" onerror="handleImageError(this)" loading="lazy" decoding="async" fetchpriority="low" class="w-14 h-20 object-cover rounded-lg shrink-0 bg-brand-dark">
                        <div class="flex-1 min-w-0">
                            <div class="flex items-center gap-2 flex-wrap">
                                <span class="px-1 py-0.5 rounded bg-[#E50914] text-white font-display text-[10px] leading-none">N</span>
                                <h4 class="text-sm font-bold text-white truncate">${{escapeHtml(m.title)}}</h4>
                                <span class="px-1.5 py-0.5 rounded bg-[#E50914] text-white text-[10px] font-extrabold">${{escapeHtml(badgeText)}}</span>
                                ${{tech.isDual ? '<span class="px-1.5 py-0.5 rounded bg-emerald-500/20 text-emerald-300 text-[10px] font-bold">Dual Audio</span>' : ''}}
                                ${{isSeries ? `<span class="px-1.5 py-0.5 rounded bg-white/10 text-gray-200 text-[10px] font-bold">${{epCount > 1 ? epCount + ' Eps' : 'Series'}}</span>` : ''}}
                                ${{isWatched ? '<span class="px-1.5 py-0.5 rounded bg-emerald-500/20 text-emerald-400 text-[10px] font-bold">✔ Watched</span>' : ''}}
                            </div>
                            <p class="text-[11px] text-brand-muted truncate mt-0.5 font-mono">${{escapeHtml(m.file_name || m.title)}}</p>
                            <div class="flex items-center gap-3 text-[11px] text-brand-muted mt-1">
                                <span class="text-emerald-400 font-bold">98% Match</span>
                                <span>⭐ ${{escapeHtml(m.rating ?? '8.0')}}</span>
                                <span>${{escapeHtml(m.year || '')}}</span>
                                <span>${{escapeHtml(m.file_size_human || 'HD')}}</span>
                                <span>${{escapeHtml(tech.source)}} • ${{escapeHtml(tech.codec)}}</span>
                            </div>
                        </div>
                        <div class="flex items-center gap-1.5 shrink-0">
                            <button onclick="toggleCardWatchlist(event, '${{escapeAttr(m.id)}}')" class="w-8 h-8 rounded-lg bg-white/5 hover:bg-white/15 flex items-center justify-center" title="My List">
                                <i class="${{inWl ? 'fa-solid text-[#E50914]' : 'fa-regular text-gray-300'}} fa-heart text-xs"></i>
                            </button>
                            <span class="px-3 py-1.5 rounded bg-white text-black font-bold text-xs">${{isSeries ? 'Episodes' : 'Play'}}</span>
                        </div>
                    </div>
                `;
            }}

            const nRibbon = `<span class="px-1 py-0.5 rounded bg-[#E50914] text-white font-display text-[11px] leading-none shadow">N</span>`;
            const typeBadge = isSeries ? `<span class="px-1.5 py-0.5 rounded bg-black/85 text-white border border-white/20 text-[9px] font-black uppercase">${{epCount > 1 ? epCount + ' Eps' : 'Series'}}</span>` : '';
            const dualBadge = (!isSeries && tech.isDual) ? `<span class="px-1.5 py-0.5 rounded bg-emerald-600 text-white text-[9px] font-black uppercase">Dual</span>` : '';
            const progressHtml = showProgressBar ? `<div class="h-1 w-full bg-white/15"><div class="h-full bg-[#E50914]" style="width:65%"></div></div>` : '';

            return `
                <div class="movie-card group relative shrink-0 w-36 sm:w-44 card-surface rounded-md overflow-hidden border border-white/5 cursor-pointer flex flex-col" onclick="openMovieDetails('${{escapeAttr(m.id)}}')">
                    <div class="relative h-52 sm:h-64 w-full bg-brand-dark overflow-hidden">
                        <img src="${{escapeAttr(posterSrc)}}" referrerpolicy="no-referrer" alt="${{escapeAttr(m.title)}}" 
                             data-title="${{escapeAttr(m.title)}}" data-year="${{escapeAttr(m.year)}}" data-quality="${{escapeAttr(badgeText)}}"
                             onerror="handleImageError(this)" 
                             loading="lazy"
                             decoding="async"
                             fetchpriority="low"
                             class="w-full h-full object-cover">
                        <div class="absolute top-2 left-2 flex flex-col gap-1 items-start">${{nRibbon}}${{typeBadge}}${{dualBadge}}</div>
                        <div class="absolute top-2 right-2 px-1.5 py-0.5 rounded bg-black/85 text-[10px] font-bold text-white border border-white/20">
                            ${{escapeHtml(badgeText)}}
                        </div>
                        <div class="absolute bottom-2 left-2 px-1.5 py-0.5 rounded bg-black/85 text-[10px] font-semibold text-white flex items-center gap-1">
                            <i class="fa-solid fa-star text-[#E50914] text-[9px]"></i> ${{escapeHtml(m.rating ?? '8.0')}}
                        </div>
                        <div class="absolute bottom-2 right-2 flex items-center gap-1">
                            <button onclick="toggleCardWatched(event, '${{escapeAttr(m.id)}}')" class="w-6 h-6 rounded-full bg-black/75 hover:bg-black flex items-center justify-center border border-white/10" title="Mark Watched">
                                <i class="${{isWatched ? 'fa-solid text-emerald-400' : 'fa-regular text-gray-300'}} fa-circle-check text-[11px]"></i>
                            </button>
                            <button onclick="toggleCardWatchlist(event, '${{escapeAttr(m.id)}}')" class="w-6 h-6 rounded-full bg-black/75 hover:bg-black flex items-center justify-center border border-white/10" title="My List">
                                <i class="${{inWl ? 'fa-solid text-[#E50914]' : 'fa-regular text-gray-300'}} fa-heart text-[11px]"></i>
                            </button>
                        </div>
                    </div>
                    ${{progressHtml}}
                    <div class="p-2.5 flex flex-col flex-1 justify-between">
                        <div>
                            <h4 class="text-xs sm:text-sm font-bold text-white line-clamp-1">${{escapeHtml(m.title)}}</h4>
                            <span class="text-[11px] text-brand-muted block mt-0.5">${{escapeHtml(m.year || '')}} • ${{escapeHtml(firstLang)}}</span>
                        </div>
                        <div class="mt-2 pt-1.5 border-t border-white/5 flex items-center justify-between text-[10px] text-brand-muted">
                            <span>${{escapeHtml(m.file_size_human || 'HD')}}</span>
                            <span class="text-white font-bold">${{isSeries ? 'Episodes →' : '▶ Play'}}</span>
                        </div>
                    </div>
                </div>
            `;
        }}

        // Categories, Quality, Facets & Calendar Filtering
        function toggleAdvancedFilters() {{
            const panel = document.getElementById('advancedFiltersPanel');
            if (panel) panel.classList.toggle('hidden');
        }}

        function toggleCalendarSection() {{
            const el = document.getElementById('calendarFilterSection');
            if (el) el.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
        }}

        function syncToggleButtonsUI() {{
            const map = [
                ['btnDualOnly', dualAudioOnly],
                ['btnNoCam', noCamOnly],
                ['btnDataSaver', dataSaverMode],
                ['btnFamilySafe', familySafeMode]
            ];
            map.forEach(([id, on]) => {{
                const b = document.getElementById(id);
                if (!b) return;
                b.className = on
                    ? 'px-2.5 py-1 rounded-lg bg-brand-gold text-white border border-brand-gold text-[11px] font-extrabold transition'
                    : 'px-2.5 py-1 rounded-lg bg-white/5 border border-white/10 text-[11px] font-semibold text-white hover:border-brand-gold transition';
            }});
        }}

        function toggleDualAudioOnly() {{ dualAudioOnly = !dualAudioOnly; syncToggleButtonsUI(); applyBrowseFilters(true); }}
        function toggleNoCamOnly() {{ noCamOnly = !noCamOnly; syncToggleButtonsUI(); applyBrowseFilters(true); }}
        function toggleDataSaverMode() {{
            dataSaverMode = !dataSaverMode;
            localStorage.setItem('cinevibe_data_saver', dataSaverMode ? '1' : '0');
            syncToggleButtonsUI();
            showToast(dataSaverMode ? 'Data Saver ON: Defaulting to 360p/480p' : 'Data Saver OFF: Defaulting to Highest HD/4K');
        }}
        function toggleFamilySafe() {{
            familySafeMode = !familySafeMode;
            localStorage.setItem('cinevibe_family_safe', familySafeMode ? '1' : '0');
            syncToggleButtonsUI();
            renderSections();
            if (hasAnyFilterActive()) applyBrowseFilters(false);
            showToast(familySafeMode ? 'Family Safe Filter ON' : 'Family Safe Filter OFF');
        }}

        function setFacetFilter(key, val) {{
            facetFilters[key] = val || '';
            const curQ = (document.getElementById('searchInput')?.value || '').trim();
            if (curQ) handleSearch(curQ);
            else if (hasAnyFilterActive()) applyBrowseFilters(true);
            else closeSearchResults();
        }}

        function setAlphaFilter(ch) {{
            facetFilters.alpha = ch;
            renderAzIndexBar();
            if (hasAnyFilterActive()) applyBrowseFilters(true);
            else closeSearchResults();
        }}

        function setSortOrder(val) {{
            sortOrder = val || 'default';
            const sel = document.getElementById('sortOrderSelect');
            if (sel) sel.value = sortOrder;
            const curQ = (document.getElementById('searchInput')?.value || '').trim();
            if (curQ) handleSearch(curQ);
            else if (hasAnyFilterActive()) applyBrowseFilters(false);
        }}

        function resetAllFilters() {{
            activeCategory = '';
            activeQuality = '';
            selectedYear = null;
            selectedMonth = null;
            dualAudioOnly = false;
            noCamOnly = false;
            sortOrder = 'default';
            facetFilters = {{ lang: '', genre: '', ott: '', format: '', size: '', alpha: '' }};
            ['filterLangSelect', 'filterGenreSelect', 'filterOttSelect', 'filterFormatSelect', 'filterSizeSelect'].forEach(id => {{
                const el = document.getElementById(id); if (el) el.value = '';
            }});
            const sortEl = document.getElementById('sortOrderSelect'); if (sortEl) sortEl.value = 'default';
            syncToggleButtonsUI();
            syncQualityPillsUI('');
            syncCategoryNavUI('');
            updateCalendarPillsUI();
            renderAzIndexBar();
            closeSearchResults();
            showToast('All filters reset');
        }}

        function hasAnyFilterActive() {{
            return Boolean(activeCategory || activeQuality || selectedYear !== null || selectedMonth !== null || dualAudioOnly || noCamOnly || sortOrder !== 'default' || Object.values(facetFilters).some(Boolean));
        }}

        function updateCalendarPillsUI() {{
            document.querySelectorAll('.year-pill').forEach(btn => {{
                btn.className = 'px-2.5 py-1 rounded-lg bg-white/5 hover:bg-white/10 text-white font-semibold shrink-0 year-pill';
            }});
            const activeYearBtn = selectedYear ? document.getElementById(`yearPill${{selectedYear}}`) : document.getElementById('yearPillAll');
            if (activeYearBtn) activeYearBtn.className = 'px-2.5 py-1 rounded-lg bg-brand-gold text-white font-bold shrink-0 year-pill';

            document.querySelectorAll('.month-pill').forEach(btn => {{
                btn.className = 'px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 text-white shrink-0 month-pill';
            }});
            const activeMonthBtn = selectedMonth ? document.getElementById(`moPill${{selectedMonth}}`) : document.getElementById('moPillAll');
            if (activeMonthBtn) activeMonthBtn.className = 'px-2 py-0.5 rounded bg-brand-gold text-white font-bold shrink-0 month-pill';
        }}

        function filterByYear(year) {{
            selectedYear = year;
            updateCalendarPillsUI();
            if (hasAnyFilterActive()) applyBrowseFilters(true);
            else closeSearchResults();
        }}

        function filterByMonth(month) {{
            selectedMonth = month;
            updateCalendarPillsUI();
            if (hasAnyFilterActive()) applyBrowseFilters(true);
            else closeSearchResults();
        }}

        function resetCalendarFilter() {{
            selectedYear = null;
            selectedMonth = null;
            updateCalendarPillsUI();
            if (hasAnyFilterActive()) applyBrowseFilters(true);
            else closeSearchResults();
        }}

        function matchesCategory(m, cat) {{
            if (!cat || cat === 'all_catalog') return true;
            const c = m.category || m.cat || '';
            const isSer = Boolean(m.tv || m.seasons || m.type === 'series' || m.type === 'kdrama' || m.type === 'anime' || c === 'series' || c === 'kdrama' || c === 'anime');
            if (cat === 'latest') return Number(m.year) >= 2024;
            if (cat === '4k') return (m.quality || '').toUpperCase().includes('4K') || (Array.isArray(m.resolutions) && m.resolutions.includes('4K')) || (Array.isArray(m.qs) && m.qs.includes('4K'));
            if (cat === 'movies') return !isSer;
            if (cat === 'series') return c === 'series';
            if (cat === 'anime') return c === 'anime';
            if (cat === 'kdrama') return c === 'kdrama';
            if (cat === 'bollywood' || cat === 'hollywood' || cat === 'south') return c === cat && !isSer;
            return c === cat;
        }}

        function matchesQuality(m, q) {{
            if (!q) return true;
            const qLow = q.toLowerCase();
            if (Array.isArray(m.resolutions) && m.resolutions.some(r => r.toLowerCase() === qLow)) return true;
            if (Array.isArray(m.qs) && m.qs.some(r => r.toLowerCase() === qLow)) return true;
            return (m.quality || '').toLowerCase().includes(qLow);
        }}

        function matchesAllFacets(m) {{
            if (familySafeMode && isAdultRisk(m)) return false;
            if (selectedYear !== null && Number(m.year) !== Number(selectedYear)) return false;
            if (selectedMonth !== null && Number(m.release_month) !== Number(selectedMonth)) return false;
            const hay = getSearchHaystack(m);
            if (dualAudioOnly && !/(dual|multi|hindi)/.test(hay)) return false;
            if (noCamOnly && /\\b(predvd|hdtc|camrip|hdts|cam)\\b/i.test(hay)) return false;
            if (facetFilters.lang && !hay.includes(facetFilters.lang)) return false;
            if (facetFilters.genre && !hay.includes(facetFilters.genre)) return false;
            if (facetFilters.ott) {{
                const ottMap = {{ nf: /\\b(nf|netflix)\\b/, amzn: /\\b(amzn|amazon|prime)\\b/, dsnp: /\\b(dsnp|hotstar|disney)\\b/, zee5: /\\bzee5\\b/, sonyliv: /\\bsonyliv\\b/, jiocinema: /\\bjiocinema\\b/, cr: /\\b(cr|crunchyroll)\\b/, atvp: /\\b(atvp|apple)\\b/ }};
                const pat = ottMap[facetFilters.ott];
                if (pat && !pat.test(hay)) return false;
            }}
            if (facetFilters.format && !hay.includes(facetFilters.format)) return false;
            if (facetFilters.size) {{
                const mb = parseSizeMb(m);
                if (facetFilters.size === 'lt400' && mb >= 400) return false;
                if (facetFilters.size === 'lt800' && mb >= 800) return false;
                if (facetFilters.size === 'lt1500' && mb >= 1500) return false;
                if (facetFilters.size === '1500-4000' && (mb < 1500 || mb > 4000)) return false;
                if (facetFilters.size === 'gt4000' && mb < 4000) return false;
            }}
            if (facetFilters.alpha) {{
                const t = String(m.title || '').trim().toUpperCase();
                if (facetFilters.alpha === '#') {{
                    if (/^[A-Z]/.test(t)) return false;
                }} else if (!t.startsWith(facetFilters.alpha)) {{
                    return false;
                }}
            }}
            return true;
        }}

        function sortMovieList(list) {{
            if (sortOrder === 'default') return list;
            const copy = [...list];
            if (sortOrder === 'year_desc') copy.sort((a, b) => (Number(b.year) || 0) - (Number(a.year) || 0));
            else if (sortOrder === 'year_asc') copy.sort((a, b) => (Number(a.year) || 9999) - (Number(b.year) || 9999));
            else if (sortOrder === 'rating_desc') copy.sort((a, b) => (Number(b.rating) || 0) - (Number(a.rating) || 0));
            else if (sortOrder === 'size_asc') copy.sort((a, b) => parseSizeMb(a) - parseSizeMb(b));
            else if (sortOrder === 'size_desc') copy.sort((a, b) => parseSizeMb(b) - parseSizeMb(a));
            else if (sortOrder === 'az') copy.sort((a, b) => String(a.title || '').localeCompare(String(b.title || '')));
            else if (sortOrder === 'za') copy.sort((a, b) => String(b.title || '').localeCompare(String(a.title || '')));
            return copy;
        }}

        function syncCategoryNavUI(cat) {{
            const navCat = cat === 'latest' ? '' : (cat === 'all_catalog' ? 'movies' : cat);
            document.querySelectorAll('.nav-link').forEach(btn => {{
                if (btn.dataset.cat === navCat) btn.classList.add('text-brand-gold', 'active-nav');
                else btn.classList.remove('text-brand-gold', 'active-nav');
            }});
            document.querySelectorAll('.pill-btn').forEach(btn => {{
                const isMatch = btn.dataset.cat === cat || (!cat && btn.dataset.cat === '');
                btn.className = isMatch
                    ? 'pill-btn px-3 py-1.5 rounded-full bg-brand-gold text-white font-bold shrink-0 transition'
                    : 'pill-btn px-3 py-1.5 rounded-full bg-brand-card hover:bg-white/10 text-white shrink-0 transition';
            }});
        }}

        function syncQualityPillsUI(q) {{
            document.querySelectorAll('.qual-pill').forEach(btn => {{
                const isMatch = btn.dataset.q === q;
                btn.className = isMatch
                    ? 'qual-pill px-2.5 py-1 rounded-lg bg-brand-gold text-white font-bold shrink-0 transition'
                    : 'qual-pill px-2.5 py-1 rounded-lg bg-white/5 hover:bg-white/10 text-white font-semibold shrink-0 transition';
            }});
        }}

        function filterByQuality(q) {{
            activeQuality = q;
            syncQualityPillsUI(q);
            const curSearch = (document.getElementById('searchInput')?.value || '').trim();
            if (curSearch) {{ handleSearch(curSearch); return; }}
            if (!hasAnyFilterActive()) {{ closeSearchResults(); return; }}
            applyBrowseFilters(true);
        }}

        function setCategory(cat) {{
            if (cat === 'kdramas') cat = 'kdrama';
            if (cat === 'latest_releases') cat = 'latest';
            if (cat === 'popular_movies') cat = '4k';
            if (cat === 'turbo') cat = 'all_catalog';

            activeCategory = cat;
            syncCategoryNavUI(cat);
            if (!hasAnyFilterActive()) {{ closeSearchResults(); return; }}
            applyBrowseFilters(true);
        }}

        function applyBrowseFilters(scrollToTop = true) {{
            const cat = activeCategory;
            const q = activeQuality;

            let localMatched = MOVIES_CATALOG.filter(m => matchesCategory(m, cat) && matchesQuality(m, q) && matchesAllFacets(m));
            let dbMatched = [];
            if (FULL_DB_INDEX && FULL_DB_INDEX.length > 0) {{
                const seenTitles = new Set(localMatched.map(m => (m.title || '').toLowerCase()));
                for (let i = 0; i < FULL_DB_INDEX.length; i++) {{
                    const item = FULL_DB_INDEX[i];
                    if (!matchesCategory(item, cat) || !matchesQuality(item, q)) continue;
                    const tLow = (item.t || '').toLowerCase();
                    if (seenTitles.has(tLow)) continue;
                    const built = buildIndexEntryMovie(item, i);
                    if (!matchesAllFacets(built)) continue;
                    seenTitles.add(tLow);
                    dbMatched.push(built);
                }}
            }}

            let combined = sortMovieList([...localMatched, ...dbMatched]);
            let note = '';
            if (combined.length === 0 && ['144p', '240p', '360p', '480p', '720p'].includes(q)) {{
                combined = sortMovieList(MOVIES_CATALOG.filter(m => matchesCategory(m, cat) && matchesAllFacets(m)));
                note = ' (Data Saver Adaptive Stream)';
            }}

            const catLabels = {{
                '': 'All Titles', 'movies': 'All Movies', 'series': 'Web Series (Episode-Wise)',
                'anime': 'Anime Collection', 'kdrama': 'K-Drama Collection', 'bollywood': 'Bollywood Movies',
                'hollywood': 'Hollywood Movies', 'south': 'South Indian Movies', '4k': '4K Ultra HD',
                'latest': 'Latest 2024–2026 Releases', 'all_catalog': 'Full CineVibe Library'
            }};
            const catLabel = catLabels[cat] || (cat ? cat.toUpperCase() : 'Filtered');
            const qLabel = q ? ` • ${{q}}` : '';
            displayCustomGrid(combined, `${{catLabel}}${{qLabel}}${{note}} (${{combined.length}} titles)`, scrollToTop);
        }}

        function setViewMode(mode) {{
            viewMode = mode === 'list' ? 'list' : 'grid';
            localStorage.setItem('cinevibe_view_mode', viewMode);
            applyGridLayoutClasses();
            if (currentGridItems.length > 0 && !document.getElementById('catalogSection').classList.contains('hidden')) {{
                displayCustomGrid(currentGridItems, document.getElementById('catalogTitle').innerText, false);
            }}
        }}

        function cycleGridDensity() {{
            const choices = [4, 5, 6];
            gridDensity = choices[(choices.indexOf(gridDensity) + 1) % choices.length];
            localStorage.setItem('cinevibe_grid_density', String(gridDensity));
            applyGridLayoutClasses();
            showToast(`Grid density: ${{gridDensity}} columns`);
        }}

        function applyGridLayoutClasses() {{
            const grid = document.getElementById('catalogGrid');
            const gBtn = document.getElementById('viewGridBtn');
            const lBtn = document.getElementById('viewListBtn');
            const dBtn = document.getElementById('densityBtn');
            if (dBtn) dBtn.innerText = `Density: ${{gridDensity}}`;
            if (gBtn) gBtn.className = viewMode === 'grid' ? 'px-2.5 py-1 rounded-lg bg-brand-gold text-white text-xs font-bold' : 'px-2.5 py-1 rounded-lg bg-white/5 text-white text-xs font-bold';
            if (lBtn) lBtn.className = viewMode === 'list' ? 'px-2.5 py-1 rounded-lg bg-brand-gold text-white text-xs font-bold' : 'px-2.5 py-1 rounded-lg bg-white/5 text-white text-xs font-bold';
            if (!grid) return;
            if (viewMode === 'list') {{
                grid.className = 'grid grid-cols-1 gap-3';
            }} else {{
                const lgCols = gridDensity === 4 ? 'lg:grid-cols-4' : gridDensity === 6 ? 'lg:grid-cols-6' : 'lg:grid-cols-5';
                grid.className = `grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 ${{lgCols}} gap-4`;
            }}
        }}

        function displayCustomGrid(list, title, scrollToTop = true) {{
            document.getElementById('heroSliderSection').classList.add('hidden');
            document.getElementById('sectionsContainer').classList.add('hidden');
            const catSec = document.getElementById('catalogSection');
            catSec.classList.remove('hidden');

            document.getElementById('catalogTitle').innerText = title;
            applyGridLayoutClasses();
            const grid = document.getElementById('catalogGrid');
            const loadMoreWrap = document.getElementById('catalogLoadMoreWrap');

            currentGridItems = list;
            currentGridRendered = 0;

            if (list.length === 0) {{
                grid.innerHTML = `
                    <div class="col-span-full py-16 text-center space-y-3">
                        <p class="text-brand-muted text-sm">No titles found for this filter/search.</p>
                        <div class="flex justify-center gap-2">
                            <button onclick="openModal('aiModal')" class="px-4 py-2 rounded-full bg-brand-gold text-white font-bold text-xs">Ask CineVibe AI</button>
                            <button onclick="openModal('requestModal')" class="px-4 py-2 rounded-full bg-white/10 text-white font-bold text-xs">Request This Title</button>
                        </div>
                    </div>`;
                loadMoreWrap.classList.add('hidden');
                return;
            }}

            grid.innerHTML = '';
            loadMoreCatalog();
            if (scrollToTop) window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}

        function loadMoreCatalog() {{
            const grid = document.getElementById('catalogGrid');
            const loadMoreWrap = document.getElementById('catalogLoadMoreWrap');
            const loadMoreBtn = document.getElementById('catalogLoadMoreBtn');
            const slice = currentGridItems.slice(currentGridRendered, currentGridRendered + GRID_PAGE_SIZE);
            grid.insertAdjacentHTML('beforeend', slice.map(m => createMovieCard(m, true)).join(''));
            currentGridRendered += slice.length;

            const remaining = currentGridItems.length - currentGridRendered;
            if (remaining > 0) {{
                loadMoreWrap.classList.remove('hidden');
                loadMoreBtn.innerText = `Load More Titles (${{remaining}} remaining)`;
            }} else {{
                loadMoreWrap.classList.add('hidden');
            }}
        }}

        function closeSearchResults() {{
            activeCategory = '';
            syncCategoryNavUI('');
            document.getElementById('heroSliderSection').classList.remove('hidden');
            document.getElementById('sectionsContainer').classList.remove('hidden');
            document.getElementById('catalogSection').classList.add('hidden');
            document.getElementById('catalogLoadMoreWrap').classList.add('hidden');
            document.getElementById('searchInput').value = '';
            document.getElementById('clearSearchBtn').classList.add('hidden');
        }}

        // Instant Search with Autocomplete, Recent History, Voice & 86K+ Live Support
        function debouncedSearch(q) {{
            const clearBtn = document.getElementById('clearSearchBtn');
            showSearchAutocomplete(q);
            if (!q.trim()) {{
                clearBtn.classList.add('hidden');
                if (searchDebounceTimer) clearTimeout(searchDebounceTimer);
                if (hasAnyFilterActive()) applyBrowseFilters(false);
                else closeSearchResults();
                return;
            }}
            clearBtn.classList.remove('hidden');
            if (searchDebounceTimer) clearTimeout(searchDebounceTimer);
            searchDebounceTimer = setTimeout(() => handleSearch(q), 120);
        }}

        function quickSearch(q) {{
            const inp = document.getElementById('searchInput');
            if (inp) inp.value = q;
            hideSearchAutocomplete();
            handleSearch(q);
        }}

        function saveRecentSearch(q) {{
            const clean = String(q || '').trim();
            if (clean.length < 2) return;
            recentSearches = [clean, ...recentSearches.filter(x => x.toLowerCase() !== clean.toLowerCase())].slice(0, 8);
            saveStore('cinevibe_recent_searches', recentSearches);
            renderRecentSearches();
        }}

        function renderRecentSearches() {{
            const el = document.getElementById('recentSearchesInline');
            if (!el) return;
            if (!recentSearches.length) {{ el.innerHTML = ''; return; }}
            el.innerHTML = `<span class="text-brand-muted ml-2 shrink-0">Recent:</span>` +
                recentSearches.slice(0, 4).map(q => `<button onclick="quickSearch('${{escapeAttr(q)}}')" class="px-2 py-0.5 rounded-full bg-white/10 hover:bg-brand-gold hover:text-white text-white shrink-0 transition">${{escapeHtml(q)}}</button>`).join('');
        }}

        function showSearchAutocomplete(q) {{
            const box = document.getElementById('searchAutocomplete');
            if (!box) return;
            const trimmed = String(q || '').trim().toLowerCase();
            if (!trimmed) {{
                if (!recentSearches.length) {{ box.classList.add('hidden'); return; }}
                box.innerHTML = `
                    <div class="flex items-center justify-between text-[11px] text-brand-muted px-1">
                        <span>Recent Searches</span>
                        <button onclick="recentSearches=[];saveStore('cinevibe_recent_searches',[]);renderRecentSearches();hideSearchAutocomplete();" class="text-rose-400 hover:underline">Clear</button>
                    </div>
                    <div class="flex flex-wrap gap-1.5">${{recentSearches.map(r => `<button onclick="quickSearch('${{escapeAttr(r)}}')" class="px-2.5 py-1 rounded-lg bg-white/5 hover:bg-brand-gold hover:text-white text-xs text-white transition">${{escapeHtml(r)}}</button>`).join('')}}</div>
                `;
                box.classList.remove('hidden');
                return;
            }}

            const tokens = trimmed.split(/\\s+/).filter(Boolean);
            const hits = [];
            const seen = new Set();
            for (const m of MOVIES_CATALOG) {{
                const hay = getSearchHaystack(m);
                if (tokens.every(t => hay.includes(t))) {{
                    hits.push(m);
                    seen.add((m.title || '').toLowerCase());
                    if (hits.length >= 6) break;
                }}
            }}
            if (hits.length < 8 && FULL_DB_INDEX.length > 0) {{
                for (let i = 0; i < FULL_DB_INDEX.length && hits.length < 8; i++) {{
                    const item = FULL_DB_INDEX[i];
                    const tLow = (item.t || '').toLowerCase();
                    if (seen.has(tLow)) continue;
                    const hay = `${{tLow}} ${{(item.fn || '').toLowerCase()}} ${{item.y || ''}}`;
                    if (tokens.every(t => hay.includes(t))) {{
                        seen.add(tLow);
                        hits.push(buildIndexEntryMovie(item, i));
                    }}
                }}
            }}

            if (!hits.length) {{ box.classList.add('hidden'); return; }}
            box.innerHTML = hits.map(m => `
                <div onclick="hideSearchAutocomplete();openMovieDetails('${{escapeAttr(m.id)}}')" class="flex items-center gap-3 p-2 rounded-xl hover:bg-white/10 cursor-pointer transition">
                    <img src="${{escapeAttr(m.poster_url)}}" referrerpolicy="no-referrer" data-title="${{escapeAttr(m.title)}}" data-year="${{escapeAttr(m.year)}}" onerror="handleImageError(this)" class="w-9 h-12 object-cover rounded-lg bg-brand-dark shrink-0">
                    <div class="flex-1 min-w-0">
                        <div class="text-xs font-bold text-white truncate">${{escapeHtml(m.title)}}</div>
                        <div class="text-[10px] text-brand-muted">${{escapeHtml(m.year || '')}} • ${{escapeHtml((m.category || 'cinema').toUpperCase())}} • ${{escapeHtml(m.quality || 'HD')}}</div>
                    </div>
                    <span class="text-[10px] text-brand-gold font-bold shrink-0">Open →</span>
                </div>
            `).join('');
            box.classList.remove('hidden');
        }}

        function hideSearchAutocomplete() {{
            document.getElementById('searchAutocomplete')?.classList.add('hidden');
        }}

        function startVoiceSearch() {{
            const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
            if (!SR) {{
                showToast('Voice search is not supported in this browser.', true);
                return;
            }}
            const rec = new SR();
            rec.lang = 'en-IN';
            rec.interimResults = false;
            const btn = document.getElementById('voiceSearchBtn');
            if (btn) btn.classList.add('animate-pulse', 'bg-rose-500', 'text-white');
            showToast('Listening... speak movie or series name');
            rec.onresult = (ev) => {{
                const text = ev.results?.[0]?.[0]?.transcript || '';
                if (text) {{
                    quickSearch(text);
                    showToast(`Voice search: "${{text}}"`);
                }}
            }};
            rec.onerror = () => showToast('Could not hear voice clearly.', true);
            rec.onend = () => {{ if (btn) btn.classList.remove('animate-pulse', 'bg-rose-500', 'text-white'); }};
            rec.start();
        }}

        function buildIndexEntryMovie(item, idx) {{
            const title = item.t || 'Untitled';
            const year = item.y || '';
            const quality = item.q || '1080p';
            const cat = item.cat || (item.tv ? 'series' : 'hollywood');
            const isSeries = Boolean(item.tv || cat === 'series' || cat === 'kdrama' || cat === 'anime');
            const catalogMatch = MOVIES_CATALOG.find(m => (m.title || '').toLowerCase() === title.toLowerCase());
            let pUrl = '';
            if (item.p) pUrl = `https://images.weserv.nl/?url=image.tmdb.org/t/p/w500${{item.p}}`;
            else if (catalogMatch && catalogMatch.poster_url) pUrl = catalogMatch.poster_url;
            else pUrl = svgPosterUrl(title, year, quality);
            const bUrl = (catalogMatch && catalogMatch.backdrop_url) ? catalogMatch.backdrop_url : pUrl;
            const entryId = `tg-${{item.id || idx}}`;
            return {{
                id: entryId,
                title: title,
                year: year,
                rating: catalogMatch ? catalogMatch.rating : 8.2,
                runtime: item.s || 'HD',
                quality: quality,
                resolutions: Array.isArray(item.qs) ? item.qs : [quality],
                category: cat,
                type: isSeries ? cat : 'movie',
                tv: isSeries,
                ep_count: item.ep || 1,
                seasons: catalogMatch ? catalogMatch.seasons : null,
                variants: catalogMatch ? catalogMatch.variants : null,
                languages: catalogMatch ? catalogMatch.languages : ['Multi-Audio'],
                genres: catalogMatch ? catalogMatch.genres : [isSeries ? 'Web Series' : 'Cinema'],
                director: catalogMatch ? catalogMatch.director : 'Verified Archive',
                cast: catalogMatch ? catalogMatch.cast : ['CineVibe Library'],
                overview: catalogMatch ? catalogMatch.overview : `Available in CineVibe Library: ${{item.fn || title}} (${{item.s || 'HD'}})`,
                poster_url: pUrl,
                backdrop_url: bUrl,
                file_name: item.fn || title,
                file_size: 0,
                file_size_human: item.s || 'HD',
                file_id: item.id || '',
                stream_msg_id: 116,
                stream_hash: 'AgADwB',
                featured: false
            }};
        }}

        function handleSearch(q) {{
            const clearBtn = document.getElementById('clearSearchBtn');
            const trimmed = (q || '').trim();
            if (!trimmed) {{
                clearBtn.classList.add('hidden');
                if (hasAnyFilterActive()) applyBrowseFilters(false);
                else closeSearchResults();
                return;
            }}
            clearBtn.classList.remove('hidden');
            saveRecentSearch(trimmed);

            const t0 = performance.now();
            const tokens = trimmed.toLowerCase().split(/\\s+/).filter(Boolean);
            const localResults = MOVIES_CATALOG.filter(m => {{
                if (!matchesCategory(m, activeCategory) || !matchesQuality(m, activeQuality) || !matchesAllFacets(m)) return false;
                const hay = getSearchHaystack(m) + ' ' + String(m.year || '');
                return tokens.every(tk => hay.includes(tk));
            }});

            let indexResults = [];
            if (FULL_DB_INDEX && FULL_DB_INDEX.length > 0) {{
                const matchedEntries = [];
                for (let i = 0; i < FULL_DB_INDEX.length; i++) {{
                    const item = FULL_DB_INDEX[i];
                    if (!matchesCategory(item, activeCategory) || !matchesQuality(item, activeQuality)) continue;
                    const hay = `${{(item.t || '').toLowerCase()}} ${{(item.fn || '').toLowerCase()}} ${{item.y || ''}}`;
                    if (tokens.every(tk => hay.includes(tk))) {{
                        matchedEntries.push({{ item, idx: i }});
                        if (matchedEntries.length >= 60) break;
                    }}
                }}
                indexResults = matchedEntries.map(({{ item, idx }}) => buildIndexEntryMovie(item, idx)).filter(matchesAllFacets);
            }}

            const seenFileIds = new Set(localResults.map(r => r.file_id).filter(Boolean));
            const seenTitles = new Set(localResults.map(r => (r.title || '').toLowerCase()));
            const filteredIndex = indexResults.filter(ir => {{
                if (ir.file_id && seenFileIds.has(ir.file_id)) return false;
                if (seenTitles.has((ir.title || '').toLowerCase())) return false;
                return true;
            }});

            const combined = sortMovieList([...localResults, ...filteredIndex]);
            const ms = Math.max(1, Math.round(performance.now() - t0));
            const indexLabel = isDbIndexLoaded ? `Catalog & 10K+ Library (${{ms}}ms)` : 'Catalog';
            displayCustomGrid(combined, `Results for "${{trimmed}}" (${{combined.length}} found • ${{indexLabel}})`, false);

            if (trimmed.length >= 3) {{
                triggerLiveRemoteSearch(trimmed, combined);
            }}
        }}

        async function triggerLiveRemoteSearch(trimmed, baseCombined) {{
            if (remoteSearchAbort) remoteSearchAbort.abort();
            remoteSearchAbort = new AbortController();
            try {{
                const res = await fetch(`${{botBaseUrl}}/api/search?q=${{encodeURIComponent(trimmed)}}`, {{
                    signal: remoteSearchAbort.signal
                }});
                if (!res || !res.ok) return;
                const data = await res.json();
                const currentVal = (document.getElementById('searchInput')?.value || '').trim();
                if (currentVal !== trimmed) return;
                if (!data || !Array.isArray(data.results) || data.results.length === 0) return;

                const existingFileIds = new Set(baseCombined.map(m => m.file_id).filter(Boolean));
                const existingTitles = new Set(baseCombined.map(m => (m.title || '').toLowerCase()));
                const extraMovies = [];
                data.results.forEach((r) => {{
                    if (!r.file_id || existingFileIds.has(r.file_id)) return;
                    const cleanTitle = (r.title || r.file_name || 'Movie').replace(/[._]+/g, ' ').trim();
                    if (existingTitles.has(cleanTitle.toLowerCase())) return;
                    const cat = r.cat || (r.tv ? 'series' : 'hollywood');
                    const quality = r.quality || '1080p';
                    const movieObj = {{
                        id: `live-${{r.file_id}}`,
                        title: cleanTitle,
                        year: r.year || 'Archive',
                        rating: 8.0,
                        runtime: r.file_size_human || 'HD',
                        quality: quality,
                        resolutions: [quality],
                        category: cat,
                        type: r.tv ? cat : 'movie',
                        tv: Boolean(r.tv),
                        languages: ['Multi-Audio'],
                        genres: [r.tv ? 'Web Series' : 'Live 86K+ Archive'],
                        director: 'Telegram Cloud Archive',
                        cast: ['Live MongoDB Match'],
                        overview: `Direct file from 86,000+ MongoDB library: ${{r.file_name || cleanTitle}} (${{r.file_size_human || 'HD'}})`,
                        poster_url: svgPosterUrl(cleanTitle, r.year || 'Archive', quality),
                        backdrop_url: svgPosterUrl(cleanTitle, r.year || 'Archive', quality),
                        file_name: r.file_name || cleanTitle,
                        file_size: r.file_size || 0,
                        file_size_human: r.file_size_human || 'HD',
                        file_id: r.file_id,
                        stream_msg_id: 116,
                        stream_hash: 'AgADwB',
                        featured: false
                    }};
                    if (!matchesCategory(movieObj, activeCategory) || !matchesQuality(movieObj, activeQuality) || !matchesAllFacets(movieObj)) return;
                    existingFileIds.add(r.file_id);
                    existingTitles.add(cleanTitle.toLowerCase());
                    LIVE_SEARCH_CACHE.set(movieObj.id, movieObj);
                    extraMovies.push(movieObj);
                }});

                if (extraMovies.length > 0) {{
                    const merged = sortMovieList([...baseCombined, ...extraMovies]);
                    displayCustomGrid(merged, `Results for "${{trimmed}}" (${{merged.length}} shown • ${{data.total}} in Live 86K+ DB)`, false);
                }}
            }} catch (e) {{}}
        }}

        function clearSearch() {{
            if (searchDebounceTimer) clearTimeout(searchDebounceTimer);
            if (remoteSearchAbort) remoteSearchAbort.abort();
            document.getElementById('searchInput').value = '';
            document.getElementById('clearSearchBtn').classList.add('hidden');
            hideSearchAutocomplete();
            if (hasAnyFilterActive()) applyBrowseFilters(true);
            else closeSearchResults();
        }}

        function openTelegramBot() {{
            if (!selectedMovie) return;
            const fileId = (selectedVariantObj && selectedVariantObj.id) || selectedMovie.file_id || '';
            const tgUrl = fileId 
                ? `https://t.me/movieDRV2bot?start=file_${{fileId}}` 
                : `https://t.me/movieDRV2bot?start=${{encodeURIComponent(selectedMovie.title)}}`;
            showToast(`Opening ${{selectedMovie.title}} in Telegram Bot...`);
            window.open(tgUrl, '_blank', 'noopener');
        }}

        // Personal Hub: Watchlist, Watched, Continue Watching, Notes, Ratings, Downloads
        function findMovieById(id) {{
            let m = MOVIES_CATALOG.find(x => x.id === id) || LIVE_SEARCH_CACHE.get(id) || userWatchlist.find(x => x.id === id) || userContinue.find(x => x.id === id);
            if (!m && FULL_DB_INDEX && FULL_DB_INDEX.length > 0) {{
                let foundIdx = -1;
                const item = FULL_DB_INDEX.find((x, idx) => {{
                    if (`tg-${{x.id || idx}}` === id) {{ foundIdx = idx; return true; }}
                    return false;
                }});
                if (item) m = buildIndexEntryMovie(item, foundIdx);
            }}
            return m || null;
        }}

        function compactSnapshot(m) {{
            return {{
                id: m.id, title: m.title, year: m.year, rating: m.rating, runtime: m.runtime,
                quality: m.quality, category: m.category, type: m.type, tv: m.tv,
                poster_url: m.poster_url, backdrop_url: m.backdrop_url, file_name: m.file_name,
                file_size_human: m.file_size_human, file_id: m.file_id, languages: m.languages,
                genres: m.genres, overview: m.overview
            }};
        }}

        function updateWatchlistBadge() {{
            const b = document.getElementById('watchlistBadge');
            if (b) b.innerText = String(userWatchlist.length);
        }}

        function toggleCardWatchlist(e, id) {{
            if (e) e.stopPropagation();
            const m = findMovieById(id);
            if (!m) return;
            toggleWatchlistObj(m);
        }}

        function toggleCurrentWatchlist() {{
            if (!selectedMovie) return;
            toggleWatchlistObj(selectedMovie);
            syncModalToolbarUI();
        }}

        function toggleWatchlistObj(m) {{
            const existsIdx = userWatchlist.findIndex(x => x.id === m.id);
            if (existsIdx !== -1) {{
                const removed = userWatchlist[existsIdx];
                userWatchlist.splice(existsIdx, 1);
                saveStore('cinevibe_watchlist', userWatchlist);
                showToast(`Removed "${{m.title}}" from Watchlist`, false, () => {{
                    userWatchlist.unshift(removed);
                    saveStore('cinevibe_watchlist', userWatchlist);
                    updateWatchlistBadge();
                    renderSections();
                }});
            }} else {{
                userWatchlist.unshift(compactSnapshot(m));
                saveStore('cinevibe_watchlist', userWatchlist);
                showToast(`Saved "${{m.title}}" to Watchlist!`);
            }}
            updateWatchlistBadge();
            renderSections();
        }}

        function toggleCardWatched(e, id) {{
            if (e) e.stopPropagation();
            const m = findMovieById(id);
            if (!m) return;
            toggleWatchedObj(m);
        }}

        function toggleCurrentWatched() {{
            if (!selectedMovie) return;
            toggleWatchedObj(selectedMovie);
            syncModalToolbarUI();
        }}

        function toggleWatchedObj(m) {{
            if (userWatched[m.id]) {{
                delete userWatched[m.id];
                showToast(`Marked "${{m.title}}" unwatched`);
            }} else {{
                userWatched[m.id] = {{ title: m.title, ts: Date.now(), poster_url: m.poster_url, year: m.year, quality: m.quality }};
                showToast(`Marked "${{m.title}}" as Watched ✔`);
            }}
            saveStore('cinevibe_watched', userWatched);
        }}

        function recordContinueWatching(m, extra = {{}}, rerender = true) {{
            if (!m || !m.id) return;
            const snap = {{ ...compactSnapshot(m), ...extra, ts: Date.now() }};
            userContinue = [snap, ...userContinue.filter(x => x.id !== m.id)].slice(0, 20);
            saveStore('cinevibe_continue', userContinue);
            if (rerender) renderSections();
        }}

        function recordDownloadLog(m, qLabel, epLabel) {{
            userDownloads = [{{
                id: m.id, title: m.title, q: qLabel, ep: epLabel || '', ts: Date.now()
            }}, ...userDownloads].slice(0, 50);
            saveStore('cinevibe_downloads', userDownloads);
        }}

        function setUserRating(stars) {{
            if (!selectedMovie) return;
            userRatings[selectedMovie.id] = stars;
            saveStore('cinevibe_ratings', userRatings);
            syncModalToolbarUI();
            showToast(`You rated "${{selectedMovie.title}}" ${{stars}}/5 ⭐`);
        }}

        function saveMovieNote(val) {{
            if (!selectedMovie) return;
            userNotes[selectedMovie.id] = val.trim();
            saveStore('cinevibe_notes', userNotes);
            const st = document.getElementById('noteSavedStatus');
            if (st) st.innerText = val.trim() ? 'Saved ✔' : '';
        }}

        function syncModalToolbarUI() {{
            if (!selectedMovie) return;
            const inWl = userWatchlist.some(x => x.id === selectedMovie.id);
            const wlBtn = document.getElementById('modalWatchlistBtn');
            if (wlBtn) {{
                wlBtn.innerHTML = inWl
                    ? '<i class="fa-solid fa-heart text-rose-500"></i><span>In Watchlist</span>'
                    : '<i class="fa-regular fa-heart text-rose-400"></i><span>Save Watchlist</span>';
            }}
            const isW = Boolean(userWatched[selectedMovie.id]);
            const wBtn = document.getElementById('modalWatchedBtn');
            if (wBtn) {{
                wBtn.innerHTML = isW
                    ? '<i class="fa-solid fa-circle-check text-emerald-400"></i><span>Watched ✔</span>'
                    : '<i class="fa-regular fa-circle-check text-emerald-400"></i><span>Mark Watched</span>';
            }}
            const rBox = document.getElementById('userStarRatingBox');
            const curStar = userRatings[selectedMovie.id] || 0;
            if (rBox) {{
                rBox.innerHTML = [1, 2, 3, 4, 5].map(n =>
                    `<button onclick="setUserRating(${{n}})" class="${{n <= curStar ? 'text-brand-gold' : 'text-gray-500 hover:text-brand-gold'}}"><i class="fa-solid fa-star"></i></button>`
                ).join('');
            }}
            const noteEl = document.getElementById('movieNoteInput');
            if (noteEl) noteEl.value = userNotes[selectedMovie.id] || '';
            const st = document.getElementById('noteSavedStatus');
            if (st) st.innerText = userNotes[selectedMovie.id] ? 'Saved ✔' : '';
        }}

        // Movie & Series Details Modal
        function openMovieDetails(id) {{
            const m = findMovieById(id);
            if (!m) return;
            selectedMovie = m;
            selectedSeasonKey = null;
            selectedEpisodeObj = null;
            selectedVariantObj = null;
            closeInlinePlayer();

            const safeBg = (m.backdrop_url || m.poster_url || svgPosterUrl(m.title, m.year, m.quality)).replace(/"/g, '%22');
            document.getElementById('modalBackdrop').style.backgroundImage = `url("${{safeBg}}")`;

            const modalPoster = document.getElementById('modalPoster');
            modalPoster.dataset.title = m.title || 'CineVibe';
            modalPoster.dataset.year = m.year || 'CineVibe';
            modalPoster.dataset.quality = m.quality || 'HD';
            modalPoster.onerror = function() {{ handleImageError(this); }};
            modalPoster.src = m.poster_url || svgPosterUrl(m.title, m.year, m.quality);
            modalPoster.alt = m.title || 'Poster';

            document.getElementById('modalQuality').innerText = m.quality || '1080p HD';
            document.getElementById('modalYear').innerText = m.year || 'Archive';
            document.getElementById('modalRuntime').innerText = `• ${{m.runtime || m.file_size_human || 'HD'}}`;
            document.getElementById('modalRating').innerHTML = `<i class="fa-solid fa-star text-[10px]"></i> ${{escapeHtml(m.rating ?? '8.0')}}`;
            document.getElementById('modalTitle').innerText = m.title || 'Untitled';
            document.getElementById('modalOriginalTitle').innerText = m.file_name || m.title || '';
            document.getElementById('modalOverview').innerText = m.overview || 'Authorized CineVibe media file.';
            document.getElementById('modalLanguages').innerText = Array.isArray(m.languages) && m.languages.length ? m.languages.join(', ') : 'Multi-Audio';

            const tech = parseMediaTechInfo(m.file_name, m.file_size_human);
            const audioBadge = document.getElementById('modalAudioBadge');
            if (audioBadge) audioBadge.innerText = tech.isDual ? 'Dual Audio' : (Array.isArray(m.languages) && m.languages[0]) || 'Original';

            // Clickable Director & Cast/Genres
            const dirName = m.director || 'CineVibe Studio';
            document.getElementById('modalDirector').innerHTML = `<button onclick="filterByTag('${{escapeAttr(dirName)}}')" class="hover:text-brand-gold underline-offset-2 hover:underline text-left">${{escapeHtml(dirName)}}</button>`;
            const tags = [...(Array.isArray(m.cast) ? m.cast.slice(0, 3) : []), ...(Array.isArray(m.genres) ? m.genres.slice(0, 3) : [])];
            document.getElementById('modalCastChips').innerHTML = tags.map(t =>
                `<button onclick="filterByTag('${{escapeAttr(t)}}')" class="px-2 py-0.5 rounded bg-white/10 hover:bg-brand-gold hover:text-white text-[10px] font-semibold text-white transition">${{escapeHtml(t)}}</button>`
            ).join('');

            const isSeries = Boolean(m.tv || m.seasons || m.type === 'series' || m.type === 'kdrama' || m.type === 'anime' || ['series', 'kdrama', 'anime'].includes(m.category));
            const seriesBox = document.getElementById('seriesEpisodeExplorer');
            if (isSeries) {{
                seriesBox.classList.remove('hidden');
                const seasons = (m.seasons && Object.keys(m.seasons).length > 0) ? m.seasons : buildFallbackSeasons(m);
                renderSeriesExplorer(seasons);
            }} else {{
                seriesBox.classList.add('hidden');
                const variants = (Array.isArray(m.variants) && m.variants.length > 0) ? m.variants : buildFallbackVariants(m);
                renderResolutionSelector(variants);
            }}

            syncModalToolbarUI();
            renderSimilarMovies(m);
            recordContinueWatching(m, {{}}, false);
            openModal('movieDetailsModal');
            fetchLiveTitleFiles(m, isSeries);
        }}

        function filterByTag(tag) {{
            closeModal('movieDetailsModal');
            quickSearch(tag);
        }}

        function updateMediaInfoStrip(fn, sizeHuman) {{
            const el = document.getElementById('mediaInfoStrip');
            if (!el) return;
            const info = parseMediaTechInfo(fn, sizeHuman);
            el.innerHTML = `
                <div><span class="text-[10px] text-brand-muted uppercase block">Source Rip</span><span class="font-bold text-white">${{escapeHtml(info.source)}}</span></div>
                <div><span class="text-[10px] text-brand-muted uppercase block">Video Codec</span><span class="font-bold text-brand-gold">${{escapeHtml(info.codec)}}</span></div>
                <div><span class="text-[10px] text-brand-muted uppercase block">Audio Track</span><span class="font-bold text-white">${{escapeHtml(info.audio)}}</span></div>
                <div><span class="text-[10px] text-brand-muted uppercase block">Subtitles</span><span class="font-bold text-emerald-400">${{escapeHtml(info.subs)}}</span></div>
                <div><span class="text-[10px] text-brand-muted uppercase block">Est. Download</span><span class="font-bold text-white">${{escapeHtml(info.eta)}}</span></div>
            `;
        }}

        function renderSimilarMovies(m) {{
            const sec = document.getElementById('similarMoviesSection');
            const grid = document.getElementById('similarMoviesGrid');
            if (!sec || !grid) return;
            const baseWord = String(m.title || '').split(/[:\\-\\(]/)[0].trim().toLowerCase();
            const sim = MOVIES_CATALOG.filter(x => x.id !== m.id && (
                (baseWord.length >= 4 && (x.title || '').toLowerCase().includes(baseWord)) ||
                (x.category === m.category && Array.isArray(x.genres) && Array.isArray(m.genres) && x.genres.some(g => m.genres.includes(g)))
            )).slice(0, 8);
            if (!sim.length) {{ sec.classList.add('hidden'); return; }}
            grid.innerHTML = sim.map(s => `
                <div onclick="openMovieDetails('${{escapeAttr(s.id)}}')" class="shrink-0 w-28 bg-brand-dark rounded-xl overflow-hidden border border-white/10 hover:border-brand-gold cursor-pointer transition p-1.5">
                    <img src="${{escapeAttr(s.poster_url)}}" referrerpolicy="no-referrer" data-title="${{escapeAttr(s.title)}}" data-year="${{escapeAttr(s.year)}}" onerror="handleImageError(this)" class="w-full h-36 object-cover rounded-lg mb-1">
                    <div class="text-[10px] font-bold text-white line-clamp-1">${{escapeHtml(s.title)}}</div>
                    <div class="text-[9px] text-brand-gold">⭐ ${{escapeHtml(s.rating ?? '8.0')}}</div>
                </div>
            `).join('');
            sec.classList.remove('hidden');
        }}

        function buildFallbackVariants(m) {{
            const baseFid = m.file_id || '';
            const baseQ = String(m.quality || '1080p').split(' ')[0];
            return [{{
                q: baseQ,
                h: baseQ.includes('4K') ? 2160 : (parseInt(baseQ, 10) || 1080),
                s: m.file_size_human || 'HD',
                id: baseFid,
                fn: m.file_name || m.title || 'video',
                adaptive: false
            }}];
        }}

        function buildFallbackSeasons(m) {{
            return {{
                "1": [{{
                    ep: 1, ep_end: 1, label: "Episode 1", combined: false, variants: buildFallbackVariants(m)
                }}]
            }};
        }}

        async function fetchLiveTitleFiles(m, isSeries) {{
            const cacheKey = `${{(m.title || '').toLowerCase()}}|${{m.year || ''}}|${{isSeries ? 1 : 0}}`;
            const badge = document.getElementById('seriesSyncBadge');
            if (TITLE_FILES_CACHE.has(cacheKey)) {{
                applyLiveTitleFiles(TITLE_FILES_CACHE.get(cacheKey), m, isSeries);
                return;
            }}
            if (titleFilesAbort) titleFilesAbort.abort();
            titleFilesAbort = new AbortController();
            if (isSeries && badge) badge.classList.remove('hidden');
            try {{
                const url = `${{botBaseUrl}}/api/title_files?title=${{encodeURIComponent(m.title || '')}}&year=${{encodeURIComponent(m.year || '')}}&tv=${{isSeries ? 'true' : 'false'}}`;
                const res = await fetch(url, {{ signal: titleFilesAbort.signal }});
                if (!res || !res.ok) return;
                const data = await res.json();
                TITLE_FILES_CACHE.set(cacheKey, data);
                if (selectedMovie && selectedMovie.id === m.id) {{
                    applyLiveTitleFiles(data, m, isSeries);
                }}
            }} catch (e) {{}} finally {{
                if (badge) badge.classList.add('hidden');
            }}
        }}

        function applyLiveTitleFiles(data, m, isSeries) {{
            if (!data) return;
            if (isSeries && data.seasons && Object.keys(data.seasons).length > 0) {{
                m.seasons = data.seasons;
                renderSeriesExplorer(data.seasons);
            }} else if (!isSeries && Array.isArray(data.variants) && data.variants.length > 0) {{
                m.variants = data.variants;
                renderResolutionSelector(data.variants);
            }}
        }}

        function renderSeriesExplorer(seasonsObj) {{
            window._activeSeasonsObj = seasonsObj;
            const seasonKeys = Object.keys(seasonsObj).sort((a, b) => Number(a) - Number(b));
            if (seasonKeys.length === 0) return;
            if (!selectedSeasonKey || !seasonsObj[selectedSeasonKey]) selectedSeasonKey = seasonKeys[0];

            const tabsEl = document.getElementById('seasonTabsContainer');
            tabsEl.innerHTML = seasonKeys.map(sk => {{
                const isAct = sk === selectedSeasonKey;
                const epsCount = (seasonsObj[sk] || []).length;
                return `<button onclick="selectSeason('${{escapeAttr(sk)}}')" class="px-3 py-1.5 rounded-xl text-xs font-bold shrink-0 transition ${{isAct ? 'bg-brand-gold text-white' : 'bg-white/5 hover:bg-white/10 text-white border border-white/10'}}">Season ${{escapeHtml(sk)}} (${{epsCount}})</button>`;
            }}).join('');

            renderSeasonEpisodes(selectedSeasonKey);
        }}

        function selectSeason(seasonKey) {{
            selectedSeasonKey = seasonKey;
            selectedEpisodeObj = null;
            renderSeriesExplorer(window._activeSeasonsObj || {{}});
        }}

        function renderSeasonEpisodes(seasonKey) {{
            const seasonsObj = window._activeSeasonsObj || {{}};
            const eps = seasonsObj[seasonKey] || [];
            const listEl = document.getElementById('episodeListContainer');
            if (eps.length === 0) {{
                listEl.innerHTML = `<div class="col-span-full text-xs text-brand-muted py-4 text-center">No episodes found in this season.</div>`;
                return;
            }}
            if (!selectedEpisodeObj || !eps.includes(selectedEpisodeObj)) selectedEpisodeObj = eps[0];

            const watchedEps = loadStore('cinevibe_watched_eps', {{}});
            listEl.innerHTML = eps.map((ep, idx) => {{
                const isAct = ep === selectedEpisodeObj;
                const bestQ = ep.variants && ep.variants[0] ? ep.variants[0].q : 'HD';
                const epKey = `${{selectedMovie?.id || ''}}_S${{seasonKey}}_${{ep.label}}`;
                const done = Boolean(watchedEps[epKey]);
                return `
                    <button onclick="selectEpisode(${{idx}})" class="p-2.5 rounded-xl text-left border transition ${{isAct ? 'bg-brand-gold text-white border-brand-gold font-extrabold' : 'bg-white/5 hover:bg-white/10 text-white border-white/10'}}">
                        <div class="flex items-center justify-between gap-1">
                            <span class="text-xs font-bold line-clamp-1">${{done ? '✔ ' : ''}}${{escapeHtml(ep.label)}}</span>
                            <span class="text-[9px] px-1.5 py-0.5 rounded ${{isAct ? 'bg-black/20 text-black' : 'bg-black/50 text-brand-gold'}}">${{escapeHtml(bestQ)}}</span>
                        </div>
                        <span class="text-[10px] block mt-0.5 ${{isAct ? 'text-white/80' : 'text-brand-muted'}}">${{ep.variants ? ep.variants.length : 1}} quality option(s)</span>
                    </button>
                `;
            }}).join('');

            document.getElementById('selectedEpisodeBadge').innerText = `Season ${{seasonKey}} • ${{selectedEpisodeObj.label}}`;
            const curIdx = eps.indexOf(selectedEpisodeObj);
            const prevBtn = document.getElementById('prevEpBtn');
            const nextBtn = document.getElementById('nextEpBtn');
            if (prevBtn) prevBtn.disabled = curIdx <= 0;
            if (nextBtn) nextBtn.disabled = curIdx >= eps.length - 1;

            const epVariants = (selectedEpisodeObj.variants && selectedEpisodeObj.variants.length > 0) ? selectedEpisodeObj.variants : buildFallbackVariants(selectedMovie);
            renderResolutionSelector(epVariants);
        }}

        function selectEpisode(idx) {{
            const seasonsObj = window._activeSeasonsObj || {{}};
            const eps = seasonsObj[selectedSeasonKey] || [];
            if (!eps[idx]) return;
            selectedEpisodeObj = eps[idx];
            selectedVariantObj = null;
            renderSeasonEpisodes(selectedSeasonKey);
        }}

        function stepEpisode(delta) {{
            const seasonsObj = window._activeSeasonsObj || {{}};
            const eps = seasonsObj[selectedSeasonKey] || [];
            const curIdx = eps.indexOf(selectedEpisodeObj);
            const nextIdx = curIdx + delta;
            if (nextIdx >= 0 && nextIdx < eps.length) {{
                selectEpisode(nextIdx);
            }}
        }}

        function renderResolutionSelector(nativeVariants) {{
            const baseFileId = (nativeVariants[0] && nativeVariants[0].id) || (selectedMovie && selectedMovie.file_id) || '';
            const baseFileName = (nativeVariants[0] && nativeVariants[0].fn) || (selectedMovie && selectedMovie.file_name) || 'video';
            const existingQs = new Set(nativeVariants.map(v => String(v.q || '').toLowerCase()));
            const allOptions = nativeVariants.map(v => ({{ ...v, adaptive: false }}));

            const adaptiveLevels = [
                {{ q: '720p', h: 720, s: 'Data Saver' }},
                {{ q: '480p', h: 480, s: 'Data Saver' }},
                {{ q: '360p', h: 360, s: 'Low Data' }},
                {{ q: '240p', h: 240, s: 'Ultra Low' }},
                {{ q: '144p', h: 144, s: 'Min Data' }}
            ];
            if (baseFileId) {{
                adaptiveLevels.forEach(lvl => {{
                    if (!existingQs.has(lvl.q.toLowerCase())) {{
                        allOptions.push({{ q: lvl.q, h: lvl.h, s: lvl.s, id: baseFileId, fn: baseFileName, adaptive: true }});
                    }}
                }});
            }}

            allOptions.sort((a, b) => (b.h || 0) - (a.h || 0));
            window._activeVariantOptions = allOptions;

            let defaultIdx = 0;
            if (activeQuality) {{
                const qIdx = allOptions.findIndex(v => v.q.toLowerCase() === activeQuality.toLowerCase());
                if (qIdx !== -1) defaultIdx = qIdx;
            }} else if (dataSaverMode) {{
                const dsIdx = allOptions.findIndex(v => v.q === '360p' || v.q === '480p');
                if (dsIdx !== -1) defaultIdx = dsIdx;
            }}
            selectedVariantObj = allOptions[defaultIdx] || allOptions[0];
            drawResolutionButtons();
        }}

        function drawResolutionButtons() {{
            const container = document.getElementById('resolutionButtonsContainer');
            const options = window._activeVariantOptions || [];
            container.innerHTML = options.map((v, idx) => {{
                const isAct = v === selectedVariantObj;
                const tag = v.adaptive ? v.s : `${{v.s}} • Direct`;
                return `
                    <button onclick="selectVariant(${{idx}})" class="px-3 py-1.5 rounded-xl text-left border transition ${{isAct ? 'bg-brand-gold text-white border-brand-gold font-extrabold' : 'bg-brand-dark hover:bg-white/10 text-white border-white/10'}}">
                        <span class="text-xs font-bold">${{escapeHtml(v.q)}}</span>
                        <span class="text-[10px] ml-1 ${{isAct ? 'text-white/80' : (v.adaptive ? 'text-[#E50914]' : 'text-emerald-400')}}">${{escapeHtml(tag)}}</span>
                    </button>
                `;
            }}).join('');

            if (selectedVariantObj) {{
                document.getElementById('selectedVariantInfo').innerText = `${{selectedVariantObj.q}} • ${{selectedVariantObj.adaptive ? 'Adaptive Stream' : selectedVariantObj.s + ' Direct'}}`;
                document.getElementById('modalQuality').innerText = selectedVariantObj.q;
                document.getElementById('modalOriginalTitle').innerText = selectedVariantObj.fn || selectedMovie?.file_name || '';
                updateMediaInfoStrip(selectedVariantObj.fn || selectedMovie?.file_name, selectedVariantObj.s || selectedMovie?.file_size_human);
            }}
        }}

        function selectVariant(idx) {{
            const options = window._activeVariantOptions || [];
            if (!options[idx]) return;
            selectedVariantObj = options[idx];
            drawResolutionButtons();
        }}

        function setActiveMirror(mode) {{
            activeMirrorMode = mode;
            document.querySelectorAll('.mirror-btn').forEach(b => {{
                const isAct = b.dataset.mirror === mode;
                b.className = isAct
                    ? 'mirror-btn px-2.5 py-1 rounded-lg bg-brand-gold text-white font-bold'
                    : 'mirror-btn px-2.5 py-1 rounded-lg bg-white/5 text-white hover:bg-white/10 font-semibold';
            }});
            showToast(`Active server switched to: ${{mode.toUpperCase()}}`);
        }}

        function buildStreamUrl(movie, mode) {{
            const v = selectedVariantObj;
            const fileId = (v && v.id) || movie.file_id || '';
            if (v && v.adaptive && fileId) {{
                const qParam = encodeURIComponent(v.q.toLowerCase());
                const titleParam = encodeURIComponent(`${{movie.title || 'CineVibe'}}`);
                return mode === 'download'
                    ? `${{botBaseUrl}}/stream_q/${{encodeURIComponent(fileId)}}?q=${{qParam}}&download=1`
                    : (mode === 'raw' ? `${{botBaseUrl}}/stream_q/${{encodeURIComponent(fileId)}}?q=${{qParam}}` : `${{botBaseUrl}}/watch_q/${{encodeURIComponent(fileId)}}?q=${{qParam}}&title=${{titleParam}}`);
            }}
            if (fileId) {{
                if (mode === 'download' || mode === 'raw' || activeMirrorMode === 'direct') {{
                    return `${{botBaseUrl}}/file/${{encodeURIComponent(fileId)}}${{mode === 'raw' ? '?stream=1' : ''}}`;
                }}
                return `${{botBaseUrl}}/watch_file/${{encodeURIComponent(fileId)}}`;
            }}
            const baseName = String((v && v.fn) || movie.file_name || movie.title || 'video').trim();
            const withExt = /\\.(mkv|mp4|avi|webm)$/i.test(baseName) ? baseName : baseName + '.mkv';
            const sanitizedName = encodeURIComponent(withExt.replace(/\\s+/g, '+'));
            return `${{botBaseUrl}}/${{movie.stream_msg_id}}/${{sanitizedName}}?hash=${{movie.stream_hash}}`;
        }}

        function markCurrentEpisodeDone() {{
            if (selectedMovie && selectedEpisodeObj && selectedSeasonKey) {{
                const watchedEps = loadStore('cinevibe_watched_eps', {{}});
                watchedEps[`${{selectedMovie.id}}_S${{selectedSeasonKey}}_${{selectedEpisodeObj.label}}`] = true;
                saveStore('cinevibe_watched_eps', watchedEps);
            }}
        }}

        function triggerStream(mode) {{
            if (!selectedMovie) return;
            const streamUrl = buildStreamUrl(selectedMovie, mode);
            const qLabel = selectedVariantObj ? selectedVariantObj.q : (selectedMovie.quality || 'HD');
            const epLabel = selectedEpisodeObj ? ` (${{selectedEpisodeObj.label}})` : '';
            markCurrentEpisodeDone();
            recordContinueWatching(selectedMovie, {{ lastEp: epLabel, lastQ: qLabel }});

            if (mode === 'stream' && activeMirrorMode === 'vlc') {{
                const rawUrl = buildStreamUrl(selectedMovie, 'raw');
                const vlcUrl = `vlc://${{rawUrl}}`;
                showToast('Launching external VLC / MX intent...');
                window.location.href = vlcUrl;
                return;
            }}

            if (mode === 'download') {{
                recordDownloadLog(selectedMovie, qLabel, epLabel);
                showToast(`Starting ${{qLabel}} download for ${{selectedMovie.title}}${{epLabel}}...`);
                const a = document.createElement('a');
                a.href = streamUrl;
                a.target = '_blank';
                a.rel = 'noopener';
                document.body.appendChild(a);
                a.click();
                a.remove();
            }} else {{
                showToast(`Streaming ${{selectedMovie.title}}${{epLabel}} in ${{qLabel}}...`);
                window.open(streamUrl, '_blank', 'noopener');
            }}
        }}

        let activeTrackKey = '';
        let inlineTracksProbedFor = '';
        let inlineUsingCompatAudio = false;
        let inlineStallTimer = null;

        function getActiveTrackKey(movie) {{
            const v = selectedVariantObj;
            const fid = (v && v.id) || (movie && movie.file_id) || '';
            if (fid) return fid;
            if (movie && movie.stream_msg_id && movie.stream_hash) {{
                return `msg_${{movie.stream_msg_id}}_${{movie.stream_hash}}`;
            }}
            return '';
        }}

        function _needsAudioCompatFromName(fn) {{
            return /\\b(ac3|eac3|e-?ac-?3|ddp|dd\\s*5|dts|truehd|atmos|flac)\\b/i.test(String(fn || ''));
        }}

        function openInlinePlayer() {{
            if (!selectedMovie) return;
            const wrap = document.getElementById('inlineVideoPlayerWrap');
            const vid = document.getElementById('inlineVideoEl');
            const titleEl = document.getElementById('inlinePlayerTitle');
            const alertBox = document.getElementById('inlinePlayerAlert');
            const fixBtn = document.getElementById('inlineFixAudioBtn');
            const v = selectedVariantObj;
            const rawFn = (v && v.fn) || selectedMovie.file_name || '';
            activeTrackKey = getActiveTrackKey(selectedMovie);
            inlineTracksProbedFor = '';
            inlineUsingCompatAudio = false;
            if (alertBox) alertBox.classList.add('hidden');
            if (inlineStallTimer) {{ clearTimeout(inlineStallTimer); inlineStallTimer = null; }}

            let rawSrc = buildStreamUrl(selectedMovie, 'raw');
            if (activeTrackKey && _needsAudioCompatFromName(rawFn) && !(v && v.adaptive) && activeMirrorMode !== 'direct') {{
                rawSrc = `${{botBaseUrl}}/stream_q/${{encodeURIComponent(activeTrackKey)}}?q=original&a=0`;
                inlineUsingCompatAudio = true;
            }} else if (v && v.adaptive) {{
                inlineUsingCompatAudio = true;
            }}

            const qLabel = v ? v.q : 'HD';
            const epLabel = selectedEpisodeObj ? ` • ${{selectedEpisodeObj.label}}` : '';
            titleEl.innerText = `${{selectedMovie.title}}${{epLabel}} (${{qLabel}})`;

            // Reset track selectors cleanly before probing file streams
            const aSel = document.getElementById('inlineAudioSelect');
            const sSel = document.getElementById('inlineSubSelect');
            const st = document.getElementById('inlineTrackStatus');
            if (aSel) {{
                aSel.innerHTML = '<option value="">Default Audio</option>';
                aSel.onfocus = () => loadInlineMediaTracks(activeTrackKey);
            }}
            if (sSel) {{
                sSel.innerHTML = '<option value="off">Off</option>';
                sSel.onfocus = () => loadInlineMediaTracks(activeTrackKey);
            }}
            if (fixBtn) fixBtn.innerText = inlineUsingCompatAudio ? '🔊 AAC Audio Active' : '🔊 Fix Audio (AAC)';
            if (st) st.innerText = inlineUsingCompatAudio ? 'AAC Audio Ready...' : 'Fast streaming...';
            vid.querySelectorAll('track').forEach(t => t.remove());

            vid.pause();
            vid.src = rawSrc;
            vid.load();
            wrap.classList.remove('hidden');

            // Resume playback timestamp & inspect browser-native multi-audio if present
            const progMap = loadStore('cinevibe_video_progress', {{}});
            const progKey = `${{selectedMovie.id}}${{epLabel}}`;
            vid.onloadedmetadata = () => {{
                if (progMap[progKey] && progMap[progKey] > 5) vid.currentTime = progMap[progKey];
                if (vid.audioTracks && vid.audioTracks.length > 1 && aSel && aSel.options.length <= 1) {{
                    aSel.innerHTML = Array.from(vid.audioTracks).map((t, i) =>
                        `<option value="native:${{i}}" ${{t.enabled ? 'selected' : ''}}>${{escapeHtml(t.label || t.language || ('Audio ' + (i + 1)))}}</option>`
                    ).join('');
                    if (st) st.innerText = `${{vid.audioTracks.length}} Native Audio`;
                }}
            }};
            // Defer track probing until AFTER playback starts smoothly so startup speed stays 100% max
            const tKeyForClosure = activeTrackKey;
            vid.onplaying = () => {{
                if (inlineStallTimer) {{ clearTimeout(inlineStallTimer); inlineStallTimer = null; }}
                if (alertBox) alertBox.classList.add('hidden');
                vid.onplaying = null;
                setTimeout(() => loadInlineMediaTracks(tKeyForClosure), 900);
                setTimeout(() => {{
                    if (!inlineUsingCompatAudio && activeTrackKey && !vid.paused && vid.currentTime > 1.5 && typeof vid.webkitAudioDecodedByteCount === 'number' && vid.webkitAudioDecodedByteCount === 0) {{
                        switchInlineAudio('0', true);
                    }}
                }}, 3000);
            }};
            vid.onwaiting = () => {{
                if (inlineStallTimer) clearTimeout(inlineStallTimer);
                inlineStallTimer = setTimeout(() => {{
                    if (alertBox) alertBox.classList.remove('hidden');
                }}, 12000);
            }};
            vid.onerror = () => {{
                if (alertBox) alertBox.classList.remove('hidden');
                if (!inlineUsingCompatAudio && activeTrackKey) {{
                    switchInlineAudio('0', true);
                }} else {{
                    showToast('Playback stalled — try Watch Player Tab or Fast Download.', true);
                }}
            }};
            setTimeout(() => loadInlineMediaTracks(tKeyForClosure), 4500);
            vid.ontimeupdate = () => {{
                if (vid.currentTime > 5) {{
                    progMap[progKey] = Math.floor(vid.currentTime);
                    saveStore('cinevibe_video_progress', progMap);
                }}
            }};
            vid.play().catch(() => {{}});
            markCurrentEpisodeDone();
            recordContinueWatching(selectedMovie, {{ lastEp: epLabel, lastQ: qLabel }}, false);
            wrap.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
        }}

        async function loadInlineMediaTracks(trackKey) {{
            if (!trackKey || inlineTracksProbedFor === trackKey) return;
            inlineTracksProbedFor = trackKey;
            const aSel = document.getElementById('inlineAudioSelect');
            const sSel = document.getElementById('inlineSubSelect');
            const st = document.getElementById('inlineTrackStatus');
            if (!trackKey) {{
                if (st) st.innerText = 'Standard Stream';
                return;
            }}
            try {{
                const ctrl = new AbortController();
                const timer = setTimeout(() => ctrl.abort(), 16000);
                const res = await fetch(`${{botBaseUrl}}/api/media_tracks/${{encodeURIComponent(trackKey)}}`, {{ signal: ctrl.signal }});
                clearTimeout(timer);
                if (!res.ok) throw new Error('Track API HTTP ' + res.status);
                const data = await res.json();
                const audios = Array.isArray(data.audio) ? data.audio : [];
                const subs = Array.isArray(data.subtitles) ? data.subtitles.filter(s => s.text_based !== false) : [];
                if (audios.length > 0 && aSel) {{
                    aSel.innerHTML = audios.map(a => `<option value="${{a.index}}">${{escapeHtml(a.label)}}</option>`).join('');
                }}
                if (subs.length > 0 && sSel) {{
                    sSel.innerHTML = '<option value="off">Off</option>' + subs.map(s => `<option value="${{s.index}}">${{escapeHtml(s.label)}}</option>`).join('');
                }}
                if (st) st.innerText = `${{audios.length || 1}} Audio • ${{subs.length}} Subtitle${{subs.length === 1 ? '' : 's'}}`;
                if (data.needs_audio_transcode && !inlineUsingCompatAudio && activeTrackKey === trackKey) {{
                    switchInlineAudio(audios[0] ? String(audios[0].index) : '0', true);
                }}
            }} catch (e) {{
                if (st) st.innerText = '1 Audio • Load SRT/VTT ready';
            }}
        }}

        function switchInlineAudio(val, autoSwitched = false) {{
            const vid = document.getElementById('inlineVideoEl');
            if (!vid || val === '') return;
            if (String(val).startsWith('native:') && vid.audioTracks) {{
                const nIdx = parseInt(val.split(':')[1], 10);
                for (let i = 0; i < vid.audioTracks.length; i++) vid.audioTracks[i].enabled = (i === nIdx);
                showToast('Switched browser audio track');
                return;
            }}
            if (!activeTrackKey) return;
            inlineUsingCompatAudio = true;
            const fixBtn = document.getElementById('inlineFixAudioBtn');
            if (fixBtn) fixBtn.innerText = '🔊 AAC Audio Active';
            const curT = Math.floor(vid.currentTime || 0);
            const v = selectedVariantObj;
            const qParam = (v && v.adaptive) ? encodeURIComponent(v.q.toLowerCase()) : 'original';
            const newSrc = `${{botBaseUrl}}/stream_q/${{encodeURIComponent(activeTrackKey)}}?q=${{qParam}}&a=${{encodeURIComponent(val)}}&t=${{curT}}`;
            vid.pause();
            vid.src = newSrc;
            vid.load();
            vid.play().catch(() => {{}});
            showToast(autoSwitched ? 'Enabling browser-compatible AAC audio...' : 'Switching audio language...');
        }}

        async function switchInlineSubtitle(val) {{
            const vid = document.getElementById('inlineVideoEl');
            if (!vid) return;
            vid.querySelectorAll('track').forEach(t => t.remove());
            for (let i = 0; i < vid.textTracks.length; i++) vid.textTracks[i].mode = 'disabled';
            if (val === 'off') return;
            if (!activeTrackKey) return;
            const subUrl = `${{botBaseUrl}}/api/subtitle/${{encodeURIComponent(activeTrackKey)}}?sub=${{encodeURIComponent(val)}}`;
            try {{
                showToast('Loading subtitle track...');
                const res = await fetch(subUrl);
                if (!res.ok) throw new Error('Subtitle unavailable');
                const vttText = await res.text();
                const blobUrl = URL.createObjectURL(new Blob([vttText], {{ type: 'text/vtt' }}));
                const tr = document.createElement('track');
                tr.kind = 'subtitles';
                tr.label = 'Subtitle ' + (Number(val) + 1);
                tr.srclang = 'en';
                tr.src = blobUrl;
                tr.dataset.subUrl = subUrl;
                tr.default = true;
                vid.appendChild(tr);
                setTimeout(() => {{ if (vid.textTracks[0]) vid.textTracks[0].mode = 'showing'; }}, 150);
                showToast('Embedded subtitle enabled');
            }} catch (e) {{
                showToast('Could not extract subtitle from stream; use + Load SRT/VTT.', true);
            }}
        }}

        function loadInlineLocalSub(input) {{
            const file = input && input.files && input.files[0];
            const vid = document.getElementById('inlineVideoEl');
            if (!file || !vid) return;
            const reader = new FileReader();
            reader.onload = () => {{
                let text = String(reader.result || '');
                if (!text.trim().startsWith('WEBVTT')) {{
                    text = 'WEBVTT\\n\\n' + text.replace(/\\r/g, '').replace(/(\\d\\d:\\d\\d:\\d\\d),(\\d\\d\\d)/g, '$1.$2');
                }}
                const blobUrl = URL.createObjectURL(new Blob([text], {{ type: 'text/vtt' }}));
                vid.querySelectorAll('track').forEach(t => t.remove());
                const tr = document.createElement('track');
                tr.kind = 'subtitles';
                tr.label = file.name;
                tr.srclang = 'en';
                tr.src = blobUrl;
                tr.default = true;
                vid.appendChild(tr);
                setTimeout(() => {{ if (vid.textTracks[0]) vid.textTracks[0].mode = 'showing'; }}, 150);
                showToast('Loaded subtitle: ' + file.name);
            }};
            reader.readAsText(file);
        }}

        function closeInlinePlayer() {{
            const wrap = document.getElementById('inlineVideoPlayerWrap');
            const vid = document.getElementById('inlineVideoEl');
            if (vid) {{ vid.pause(); vid.removeAttribute('src'); vid.load(); }}
            if (wrap) wrap.classList.add('hidden');
        }}

        function setPlaybackSpeed(spd) {{
            const vid = document.getElementById('inlineVideoEl');
            if (vid) vid.playbackRate = parseFloat(spd) || 1;
        }}

        function copyStreamLink() {{
            if (!selectedMovie) return;
            copyTextSafe(buildStreamUrl(selectedMovie, 'stream'), 'Stream link copied to clipboard!');
        }}

        function copyTelegramPost() {{
            if (!selectedMovie) return;
            const m = selectedMovie;
            const url = buildShareDeepLink(m.id);
            const text = `🎬 *${{m.title}}* (${{m.year || ''}})\\n⭐ Rating: ${{m.rating ?? '8.0'}}\\n📀 Quality: ${{selectedVariantObj ? selectedVariantObj.q : m.quality}}\\n🔗 Watch/Download: ${{url}}`;
            copyTextSafe(text, 'Formatted post copied!');
        }}

        function buildShareDeepLink(id) {{
            const u = new URL(window.location.href);
            u.search = '?movie=' + encodeURIComponent(id);
            return u.toString();
        }}

        function copyShareDeepLink() {{
            if (!selectedMovie) return;
            copyTextSafe(buildShareDeepLink(selectedMovie.id), 'Shareable CineVibe movie link copied!');
        }}

        function shareWhatsApp() {{
            if (!selectedMovie) return;
            const msg = `Watch & Download "${{selectedMovie.title}}" (${{selectedMovie.year || ''}}) in 144p–4K on CineVibe: ${{buildShareDeepLink(selectedMovie.id)}}`;
            window.open(`https://wa.me/?text=${{encodeURIComponent(msg)}}`, '_blank', 'noopener');
        }}

        function openQrModal() {{
            if (!selectedMovie) return;
            const url = buildStreamUrl(selectedMovie, 'stream');
            document.getElementById('qrCodeImg').src = `https://api.qrserver.com/v1/create-qr-code/?size=220x220&data=${{encodeURIComponent(url)}}`;
            document.getElementById('qrLabelText').innerText = `${{selectedMovie.title}} (${{selectedVariantObj ? selectedVariantObj.q : 'HD'}})`;
            openModal('qrModal');
        }}

        function openTrailerModal() {{
            if (!selectedMovie) return;
            document.getElementById('trailerModalTitle').innerText = `${{selectedMovie.title}} — Official Trailer`;
            const ytQuery = `${{selectedMovie.title}} ${{selectedMovie.year || ''}} official trailer`;
            document.getElementById('trailerYoutubeBtn').href = `https://www.youtube.com/results?search_query=${{encodeURIComponent(ytQuery)}}`;
            openModal('trailerModal');
        }}

        function openSubtitleSearch() {{
            if (!selectedMovie) return;
            window.open(`https://www.opensubtitles.org/en/search2/sublanguageid-all/moviename-${{encodeURIComponent(selectedMovie.title)}}`, '_blank', 'noopener');
        }}

        function openPosterLightbox() {{
            const poster = document.getElementById('modalPoster');
            if (!poster || !poster.src) return;
            document.getElementById('lightboxImg').src = poster.src;
            openModal('posterLightbox');
        }}

        function copyTextSafe(text, okMsg) {{
            if (navigator.clipboard && navigator.clipboard.writeText) {{
                navigator.clipboard.writeText(text).then(() => showToast(okMsg)).catch(() => fallbackCopyText(text, okMsg));
            }} else {{
                fallbackCopyText(text, okMsg);
            }}
        }}

        function fallbackCopyText(text, okMsg = 'Copied to clipboard!') {{
            try {{
                const ta = document.createElement('textarea');
                ta.value = text;
                ta.style.position = 'fixed';
                ta.style.opacity = '0';
                document.body.appendChild(ta);
                ta.select();
                const ok = document.execCommand('copy');
                ta.remove();
                showToast(ok ? okMsg : 'Copy failed — please copy manually.', !ok);
            }} catch (e) {{
                showToast('Copy failed — clipboard unavailable.', true);
            }}
        }}

        // Personal Cinema Hub Drawer
        function openLibraryHub(tab = 'watchlist') {{
            openModal('libraryHubModal');
            switchHubTab(tab);
        }}

        function switchHubTab(tab) {{
            document.querySelectorAll('.hub-tab').forEach(b => {{
                const act = b.dataset.hub === tab;
                b.className = act
                    ? 'hub-tab px-3 py-2 font-bold text-brand-gold border-b-2 border-brand-gold shrink-0'
                    : 'hub-tab px-3 py-2 font-bold text-brand-muted hover:text-white shrink-0';
            }});
            const box = document.getElementById('libraryHubContent');
            if (!box) return;

            if (tab === 'watchlist') {{
                box.innerHTML = renderHubListHtml(userWatchlist, 'No saved titles yet. Click ❤️ on any movie or series!');
            }} else if (tab === 'continue') {{
                box.innerHTML = renderHubListHtml(userContinue, 'No recently played titles yet.');
            }} else if (tab === 'watched') {{
                const list = Object.entries(userWatched).map(([id, v]) => ({{ id, ...v }}));
                box.innerHTML = renderHubListHtml(list, 'No watched titles marked yet.');
            }} else if (tab === 'downloads') {{
                if (!userDownloads.length) {{ box.innerHTML = '<p class="text-xs text-brand-muted py-8 text-center">No downloads logged yet.</p>'; return; }}
                box.innerHTML = userDownloads.map(d => `
                    <div class="p-3 rounded-xl bg-white/5 border border-white/10 flex items-center justify-between text-xs cursor-pointer hover:border-brand-gold/40" onclick="closeModal('libraryHubModal');openMovieDetails('${{escapeAttr(d.id)}}')">
                        <div>
                            <div class="font-bold text-white">${{escapeHtml(d.title)}} ${{escapeHtml(d.ep || '')}}</div>
                            <div class="text-[10px] text-brand-muted">${{escapeHtml(d.q)}} • ${{new Date(d.ts).toLocaleString()}}</div>
                        </div>
                        <span class="text-brand-gold font-bold">Open →</span>
                    </div>
                `).join('');
            }} else if (tab === 'requests') {{
                if (!userRequests.length) {{ box.innerHTML = '<p class="text-xs text-brand-muted py-8 text-center">No movie requests submitted yet. Click Request in header!</p>'; return; }}
                box.innerHTML = userRequests.map(r => {{
                    const fulfilled = MOVIES_CATALOG.some(m => (m.title || '').toLowerCase().includes((r.title || '').toLowerCase()));
                    return `
                        <div class="p-3 rounded-xl bg-white/5 border border-white/10 flex items-center justify-between text-xs">
                            <div>
                                <div class="font-bold text-white">${{escapeHtml(r.title)}} (${{escapeHtml(r.year || 'Any')}})</div>
                                <div class="text-[10px] text-brand-muted">${{escapeHtml(r.type)}} • ${{escapeHtml(r.language)}} • ${{escapeHtml(r.quality)}}</div>
                            </div>
                            <span class="px-2 py-0.5 rounded text-[10px] font-bold ${{fulfilled ? 'bg-emerald-500/20 text-emerald-400' : 'bg-[#E50914]/15 text-white'}}">${{fulfilled ? '✔ Available' : 'Queued'}}</span>
                        </div>
                    `;
                }}).join('');
            }} else if (tab === 'backup') {{
                box.innerHTML = `
                    <div class="p-4 rounded-2xl bg-white/5 border border-white/10 space-y-3 text-xs">
                        <p class="text-brand-muted">Export your Watchlist, Watched status, Continue Watching, Notes & Ratings as a JSON backup or restore on another device.</p>
                        <div class="flex flex-wrap gap-2">
                            <button onclick="exportUserBackup()" class="px-4 py-2 rounded-xl bg-brand-gold text-white font-bold">Export My Data (.json)</button>
                            <label class="px-4 py-2 rounded-xl bg-white/10 hover:bg-white/20 text-white font-bold cursor-pointer">
                                Import Backup <input type="file" accept=".json" class="hidden" onchange="importUserBackup(this)">
                            </label>
                            <button onclick="clearUserHubData()" class="px-4 py-2 rounded-xl bg-rose-500/20 text-rose-300 font-bold">Clear All History</button>
                        </div>
                    </div>
                `;
            }}
        }}

        function renderHubListHtml(list, emptyMsg) {{
            if (!list || !list.length) return `<p class="text-xs text-brand-muted py-8 text-center">${{emptyMsg}}</p>`;
            return `<div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5">` + list.map(m => `
                <div onclick="closeModal('libraryHubModal');openMovieDetails('${{escapeAttr(m.id)}}')" class="p-2.5 rounded-xl bg-white/5 hover:bg-white/10 border border-white/10 flex items-center gap-3 cursor-pointer transition">
                    <img src="${{escapeAttr(m.poster_url || svgPosterUrl(m.title, m.year, m.quality))}}" referrerpolicy="no-referrer" data-title="${{escapeAttr(m.title)}}" data-year="${{escapeAttr(m.year)}}" onerror="handleImageError(this)" class="w-11 h-16 object-cover rounded-lg bg-brand-dark shrink-0">
                    <div class="min-w-0 flex-1">
                        <div class="text-xs font-bold text-white truncate">${{escapeHtml(m.title)}}</div>
                        <div class="text-[10px] text-brand-muted">${{escapeHtml(m.year || '')}} • ${{escapeHtml(m.lastQ || m.quality || 'HD')}} ${{escapeHtml(m.lastEp || '')}}</div>
                    </div>
                    <span class="text-brand-gold text-xs font-bold">Open →</span>
                </div>
            `).join('') + `</div>`;
        }}

        function exportUserBackup() {{
            const data = {{
                watchlist: userWatchlist, watched: userWatched, continueWatching: userContinue,
                downloads: userDownloads, ratings: userRatings, notes: userNotes, requests: userRequests
            }};
            const a = document.createElement('a');
            a.href = 'data:application/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(data, null, 2));
            a.download = 'cinevibe_my_hub_backup.json';
            document.body.appendChild(a);
            a.click();
            a.remove();
            showToast('Backup exported!');
        }}

        function importUserBackup(input) {{
            const file = input.files?.[0];
            if (!file) return;
            const reader = new FileReader();
            reader.onload = () => {{
                try {{
                    const d = JSON.parse(reader.result);
                    if (Array.isArray(d.watchlist)) {{ userWatchlist = d.watchlist; saveStore('cinevibe_watchlist', userWatchlist); }}
                    if (d.watched) {{ userWatched = d.watched; saveStore('cinevibe_watched', userWatched); }}
                    if (Array.isArray(d.continueWatching)) {{ userContinue = d.continueWatching; saveStore('cinevibe_continue', userContinue); }}
                    if (Array.isArray(d.downloads)) {{ userDownloads = d.downloads; saveStore('cinevibe_downloads', userDownloads); }}
                    if (d.ratings) {{ userRatings = d.ratings; saveStore('cinevibe_ratings', userRatings); }}
                    if (d.notes) {{ userNotes = d.notes; saveStore('cinevibe_notes', userNotes); }}
                    if (Array.isArray(d.requests)) {{ userRequests = d.requests; saveStore('cinevibe_requests', userRequests); }}
                    updateWatchlistBadge();
                    renderSections();
                    switchHubTab('watchlist');
                    showToast('Backup restored successfully!');
                }} catch (e) {{ showToast('Invalid backup file.', true); }}
            }};
            reader.readAsText(file);
        }}

        function clearUserHubData() {{
            userWatchlist = []; userWatched = {{}}; userContinue = []; userDownloads = [];
            saveStore('cinevibe_watchlist', []); saveStore('cinevibe_watched', {{}});
            saveStore('cinevibe_continue', []); saveStore('cinevibe_downloads', []);
            updateWatchlistBadge();
            renderSections();
            switchHubTab('watchlist');
            showToast('Personal hub cleared.');
        }}

        // Community Requests & Broken Link Reports
        async function submitMovieRequest(e) {{
            e.preventDefault();
            const payload = {{
                title: document.getElementById('reqTitleInput').value.trim(),
                year: document.getElementById('reqYearInput').value.trim(),
                type: document.getElementById('reqTypeInput').value,
                language: document.getElementById('reqLangInput').value,
                quality: document.getElementById('reqQualInput').value,
                notes: document.getElementById('reqNotesInput').value.trim(),
                ts: Date.now()
            }};
            if (!payload.title) return;
            userRequests.unshift(payload);
            saveStore('cinevibe_requests', userRequests);
            try {{
                await fetch(`${{botBaseUrl}}/api/request`, {{
                    method: 'POST', headers: {{ 'Content-Type': 'application/json' }}, body: JSON.stringify(payload)
                }});
            }} catch (err) {{}}
            if (e && e.target && typeof e.target.reset === 'function') e.target.reset();
            closeModal('requestModal');
            showToast(`Request submitted for "${{payload.title}}"!`);
        }}

        function openReportModal() {{
            if (!selectedMovie) return;
            document.getElementById('reportMovieName').innerText = `${{selectedMovie.title}} (${{selectedVariantObj ? selectedVariantObj.q : 'HD'}})`;
            openModal('reportModal');
        }}

        async function submitBrokenReport(e) {{
            e.preventDefault();
            if (!selectedMovie) return;
            const payload = {{
                movie_id: selectedMovie.id,
                title: selectedMovie.title,
                file_id: (selectedVariantObj && selectedVariantObj.id) || selectedMovie.file_id || '',
                issue: document.getElementById('reportIssueSelect').value,
                details: document.getElementById('reportDetailsInput').value.trim()
            }};
            try {{
                await fetch(`${{botBaseUrl}}/api/report`, {{
                    method: 'POST', headers: {{ 'Content-Type': 'application/json' }}, body: JSON.stringify(payload)
                }});
            }} catch (err) {{}}
            if (e && e.target && typeof e.target.reset === 'function') e.target.reset();
            closeModal('reportModal');
            showToast('Thank you! Issue reported to CineVibe admins.');
        }}

        // CineVibe Gemini AI Search
        function runAiPreset(promptText) {{
            document.getElementById('aiQueryInput').value = promptText;
            askGeminiAI();
        }}

        async function askGeminiAI() {{
            const query = document.getElementById('aiQueryInput').value.trim();
            if (!query) {{
                showToast("Please enter a question or query for CineVibe AI!", true);
                return;
            }}

            const btn = document.getElementById('aiSubmitBtn');
            btn.innerHTML = `<i class="fa-solid fa-circle-notch fa-spin"></i><span>Analyzing with Gemini AI...</span>`;
            btn.disabled = true;

            const resContainer = document.getElementById('aiResponseContainer');
            const answerText = document.getElementById('aiAnswerText');
            const matchedCards = document.getElementById('aiMatchedCards');

            try {{
                const qLower = query.toLowerCase();
                let matched = MOVIES_CATALOG.filter(m => 
                    qLower.includes((m.title || '').toLowerCase()) ||
                    (Array.isArray(m.genres) && m.genres.some(g => qLower.includes(String(g).toLowerCase()))) ||
                    (Array.isArray(m.languages) && m.languages.some(l => qLower.includes(String(l).toLowerCase()))) ||
                    (qLower.includes('anime') && m.category === 'anime') ||
                    ((qLower.includes('kdrama') || qLower.includes('k-drama') || qLower.includes('korea')) && m.category === 'kdrama') ||
                    (qLower.includes('bollywood') && m.category === 'bollywood') ||
                    (qLower.includes('hollywood') && m.category === 'hollywood') ||
                    (qLower.includes('south') && m.category === 'south') ||
                    (qLower.includes('action') && Array.isArray(m.genres) && m.genres.includes('Action')) ||
                    (qLower.includes('comedy') && Array.isArray(m.genres) && m.genres.includes('Comedy')) ||
                    (qLower.includes('4k') && (m.quality || '').includes('4K')) ||
                    (m.year && qLower.includes(String(m.year)))
                );

                if (matched.length < 3 && FULL_DB_INDEX && FULL_DB_INDEX.length > 0) {{
                    const words = qLower.split(/\\s+/).filter(w => w.length >= 4 && !['movies', 'movie', 'dikhao', 'suggest', 'best', 'with', 'that', 'this', 'from', 'night'].includes(w));
                    if (words.length > 0) {{
                        for (let i = 0; i < FULL_DB_INDEX.length && matched.length < 6; i++) {{
                            const item = FULL_DB_INDEX[i];
                            const hay = `${{item.t || ''}} ${{item.y || ''}}`.toLowerCase();
                            if (words.some(w => hay.includes(w))) {{
                                matched.push(buildIndexEntryMovie(item, i));
                            }}
                        }}
                    }}
                }}

                let aiText = "";
                if (geminiApiKey) {{
                    const catalogBrief = MOVIES_CATALOG.slice(0, 80).map(m => `${{m.title}} (${{m.year}}, ${{(m.genres || []).join('/')}})`).join(', ');
                    const models = ['gemini-2.5-flash', 'gemini-2.0-flash'];
                    for (const model of models) {{
                        try {{
                            const response = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${{model}}:generateContent?key=${{encodeURIComponent(geminiApiKey)}}`, {{
                                method: 'POST',
                                headers: {{ 'Content-Type': 'application/json' }},
                                body: JSON.stringify({{
                                    contents: [{{
                                        parts: [{{
                                            text: `You are CineVibe AI Movie Concierge. The available catalog includes: ${{catalogBrief}}. User asked: "${{query}}". Respond in 2-3 friendly, cinematic sentences with the best matching title from the catalog.`
                                        }}]
                                    }}]
                                }})
                            }});
                            const data = await response.json();
                            const textPart = data?.candidates?.[0]?.content?.parts?.[0]?.text;
                            if (response.ok && textPart) {{
                                aiText = textPart;
                                break;
                            }}
                        }} catch (e) {{}}
                    }}
                }}

                if (!aiText) {{
                    if (matched.length > 0) {{
                        aiText = `Found ${{matched.length}} great cinema titles matching "${{query}}" in CineVibe! Recommended pick: ${{matched[0].title}} (${{matched[0].year}}).`;
                    }} else {{
                        aiText = `Here are our top recommended releases matching your cinema vibe! Explore our 4K UHD and featured catalog below.`;
                    }}
                }}

                answerText.innerText = aiText;
                const displayMatched = (matched.length > 0 ? matched : MOVIES_CATALOG).slice(0, 6);
                matchedCards.innerHTML = `
                    <div class="grid grid-cols-2 sm:grid-cols-3 gap-2.5 pt-2">
                        ${{displayMatched.map(m => `
                            <div class="bg-brand-card p-2 rounded-xl border border-white/5 cursor-pointer hover:border-brand-gold/40 transition" onclick="closeModal('aiModal'); openMovieDetails('${{escapeAttr(m.id)}}')">
                                <img src="${{escapeAttr(m.poster_url || svgPosterUrl(m.title, m.year, m.quality))}}" referrerpolicy="no-referrer"
                                     data-title="${{escapeAttr(m.title)}}" data-year="${{escapeAttr(m.year)}}" data-quality="${{escapeAttr(m.quality || 'HD')}}"
                                     class="w-full h-28 object-cover rounded-lg mb-1.5" onerror="handleImageError(this)">
                                <h5 class="text-[11px] font-bold text-white line-clamp-1">${{escapeHtml(m.title)}}</h5>
                                <span class="text-[10px] text-brand-gold font-bold">⭐ ${{escapeHtml(m.rating ?? '8.0')}}</span>
                            </div>
                        `).join('')}}
                    </div>
                `;
                resContainer.classList.remove('hidden');

            }} catch (err) {{
                showToast("AI Service temporarily offline. Showing catalog matches.", true);
            }} finally {{
                btn.innerHTML = `<i class="fa-solid fa-sparkles"></i><span>Ask CineVibe AI</span>`;
                btn.disabled = false;
            }}
        }}

        function refreshAllCaches() {{
            TITLE_FILES_CACHE.clear();
            LIVE_SEARCH_CACHE.clear();
            autoSyncLiveCatalog();
            loadFullDatabaseIndex();
            showToast('Refreshing live catalog & 10K+ index...');
        }}

        function saveSettings() {{
            let newUrl = document.getElementById('botBaseUrlInput').value.trim().replace(/\\/+$/, '');
            if (!newUrl || !/^https?:\\/\\//i.test(newUrl)) {{
                newUrl = DEFAULT_BOT_URL;
                document.getElementById('botBaseUrlInput').value = newUrl;
            }}
            const urlChanged = newUrl !== botBaseUrl;
            botBaseUrl = newUrl;
            geminiApiKey = document.getElementById('geminiApiKeyInput').value.trim();
            const customAvatarUrl = (document.getElementById('profileCustomUrlInput')?.value || '').trim();
            userProfile = {{
                avatar: (userProfile && userProfile.avatar) || 'smiley',
                customUrl: /^https?:\\/\\//i.test(customAvatarUrl) ? customAvatarUrl : ''
            }};
            saveStore('cinevibe_profile', userProfile);
            renderProfileAvatar();

            localStorage.setItem('cinevibe_bot_url', botBaseUrl);
            localStorage.setItem('cinevibe_gemini_key', geminiApiKey);

            showToast("Profile & stream engine settings saved!");
            closeModal('settingsModal');
            if (urlChanged) {{
                autoSyncLiveCatalog();
                checkStreamerHealth(false);
            }}
        }}

        // Modal Helpers
        function openModal(id) {{
            const el = document.getElementById(id);
            if (el) el.classList.remove('hidden');
        }}
        function closeModal(id) {{
            if (id === 'movieDetailsModal') closeInlinePlayer();
            const el = document.getElementById(id);
            if (el) el.classList.add('hidden');
        }}

        function runToastUndo() {{
            if (typeof toastUndoFn === 'function') {{
                const fn = toastUndoFn;
                toastUndoFn = null;
                fn();
                document.getElementById('toastUndoBtn')?.classList.add('hidden');
            }}
        }}

        function showToast(msg, isError = false, undoCallback = null) {{
            const toast = document.getElementById('toast');
            const undoBtn = document.getElementById('toastUndoBtn');
            document.getElementById('toastMsg').innerText = msg;
            document.getElementById('toastIcon').className = isError 
                ? 'fa-solid fa-circle-exclamation text-rose-500 text-lg shrink-0'
                : 'fa-solid fa-circle-check text-brand-gold text-lg shrink-0';
            toastUndoFn = typeof undoCallback === 'function' ? undoCallback : null;
            if (undoBtn) {{
                if (toastUndoFn) undoBtn.classList.remove('hidden');
                else undoBtn.classList.add('hidden');
            }}
            toast.classList.remove('translate-y-24', 'opacity-0', 'pointer-events-none');
            toast.classList.add('pointer-events-auto');
            if (toastTimer) clearTimeout(toastTimer);
            toastTimer = setTimeout(() => {{
                toast.classList.add('translate-y-24', 'opacity-0', 'pointer-events-none');
                toast.classList.remove('pointer-events-auto');
            }}, undoCallback ? 5000 : 3500);
        }}
    </script>
</body>
</html>
'''

with open(os.path.join(OUTPUT_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(html_content)

shutil.copyfile(os.path.join(OUTPUT_DIR, "index.html"), os.path.join(OUTPUT_DIR, "200.html"))

print("Clean public website generated successfully in index.html & 200.html!")

