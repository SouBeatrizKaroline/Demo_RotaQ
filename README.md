# RotaQ — Documentação Técnica, Científica e de Produto

## 1. Visão Geral e Apresentação Institucional
- **Propósito:** Promover autonomia, previsibilidade e bem-estar sensorial para pessoas autistas no deslocamento urbano, na educação e no trabalho.
- **Arquitetura Integrada:** Física Acústica/Fotometria (dB(A) + FFT 2–5 kHz + Flicker 100–120 Hz), Bioengenharia (HRV RMSSD + EDA) e Computação Quântica em Qiskit (QAOA com formulação QUBO/Ising + QSVM com `ZZFeatureMap` e `FidelityQuantumKernel`).

## 2. Identidade Visual e Design Tokens (TEA)
- Fundo Primário: `#F4F3EF` (Off-White quente contra fotofobia)
- Superfície de Cartões: `#FAF9F7` | Borda: `#DDDCD6`
- Verde-Sálvia (Calma / Rota QAOA): `#3B7A57` / `#5A8268`
- Azul-Ardósia (Modo Pausa / Institucional): `#3A608F` / `#4A6482`
- Âmbar Suave (Atenção preventiva): `#C48A2C`
- Terracota Suave (Alerta elevado sem vermelho neon): `#B85D43`
- Texto Principal: `#22252A` (contraste > 11:1)
- Botões primários: altura mínima `56 px`, espaçamento mínimo `16 px`, tipografia sem serifa >= `16 px`.

## 3. Estrutura do Pacote
- `backend/`: API FastAPI, motor Qiskit (`quantum/qaoa_router.py`, `quantum/qsvm_overload.py`) e análise acústica FFT (`physics/acoustic_fft.py`).
- `mobile_android/`: App React Native / Expo configurado em `eas.json` para gerar `.APK` Android (`preview`) e `.AAB`/`.IPA` (`production`).
- `web_pwa/`: Aplicação Web responsiva (Desktop, Tablet e Mobile) com Service Worker offline (`sw.js`) e roteamento real por ruas (OSRM + Leaflet).
- `design_e_imagens/`: Logotipo oficial, 4 estados da mascote Quanta, 5 telas protótipo e 6 gráficos/diagramas técnicos.
- `documentacao/`: Este guia completo de arquitetura, requisitos IEEE 830 e instruções de execução.

## 4. Requisitos Padronizados (IEEE 830)
- **RF01:** Roteamento multiobjetivo via QAOA (tempo, dBA, flicker e transições).
- **RF02:** Classificação QSVM de sobrecarga alostática (HRV, EDA, dBA, flicker).
- **RF03:** Modo Pausa guiado (4s) e cartões literais de CAA 100% offline.
- **RF04:** Gamificação ética (Refúgios Calmos e selos preventivos sem punições).
- **RNF01–RNF04:** Latência < 2s, WCAG 2.2 AA/AAA, criptografia local AES-256 (LGPD) e operação offline.

## 5. Como Executar e Gerar o APK
1. **Backend Qiskit:** `cd backend && pip install -r requirements.txt && uvicorn main:app --reload`
2. **Web / PWA:** `cd web_pwa && python3 -m http.server 8080`
3. **Android (.APK):** `cd mobile_android && npm install && npx eas build -p android --profile preview`
