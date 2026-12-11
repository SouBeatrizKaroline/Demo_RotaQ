# Base Cientifica do RotaQ

O **RotaQ** integra roteamento urbano de baixo estimulo (OpenStreetMap, Nominatim, OSRM, Overpass API e QAOA), analise acustica FFT em tempo real (Web Audio API), cartoes CAA offline e classificacao de sobrecarga sensorial (QSVM / IBM Qiskit):

- **QSVM e modelos hibridos em sinais fisiologicos para TEA (2025 e 2026)**: estudos recentes demonstram alta acuracia de QSVM com amplitude embedding (ate 98,9% em canais reduzidos de EEG) e modelos hibridos Transformer-QNN (92,1% e F1 de 0,915 no conjunto BCIAUT-P300), alem de avaliacoes multi-coorte usando `PegasosQSVC` do IBM Qiskit.
- **Tecnologias assistivas adaptativas em TEA com ansiedade e depressao (*MDPI Technologies*, 2025)**: reforca que a personalizacao sensorial e a regulacao emocional sao essenciais para qualidade de vida e autonomia.
- **Privacidade e uso offline (LGPD)**: processar FFT acustica e manter cartoes CAA e ciclo de respiracao 4s localmente no aparelho garante resposta imediata em crises mesmo sem internet e sem enviar audio ou diagnosticos para servidores.
