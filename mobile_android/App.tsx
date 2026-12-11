import React, { useState } from 'react';
import { SafeAreaView, View, Text, TextInput, TouchableOpacity, StyleSheet, ScrollView } from 'react-native';
import { COLORS, SPACING } from './src/theme/tokens';

type Tab = 'mapa' | 'caa' | 'perfil';

export default function App() {
  const [tab, setTab] = useState<Tab>('mapa');
  const [origin, setOrigin] = useState('Marco Zero, Recife');
  const [destination, setDestination] = useState('Porto Digital, Recife');
  const [routeSummary, setRouteSummary] = useState('Toque em Buscar Rota Real (OSRM) para consultar o trajeto.');
  const [loading, setLoading] = useState(false);

  async function fetchLiveRoute() {
    setLoading(true);
    try {
      const g1 = await fetch(`https://nominatim.openstreetmap.org/search?format=json&limit=1&q=${encodeURIComponent(origin)}`).then(r => r.json());
      const g2 = await fetch(`https://nominatim.openstreetmap.org/search?format=json&limit=1&q=${encodeURIComponent(destination)}`).then(r => r.json());
      if (!g1.length || !g2.length) {
        setRouteSummary('Endereco nao encontrado no OpenStreetMap.');
        return;
      }
      const url = `https://router.project-osrm.org/route/v1/foot/${g1[0].lon},${g1[0].lat};${g2[0].lon},${g2[0].lat}?alternatives=true&overview=false`;
      const osrm = await fetch(url).then(r => r.json());
      const routes = osrm.routes || [];
      if (!routes.length) {
        setRouteSummary('Nenhuma rota a pe retornada pelo OSRM.');
        return;
      }
      const chosen = routes[routes.length - 1];
      setRouteSummary(`Rota real OSRM (${routes.length} opcoes): ${(chosen.distance / 1000).toFixed(2)} km em ${Math.round(chosen.duration / 60)} min.`);
    } catch {
      setRouteSummary('Sem conexao no momento. Cartoes CAA e ciclo de respiracao continuam disponiveis offline.');
    } finally {
      setLoading(false);
    }
  }

  return (
    <SafeAreaView style={styles.container}>
      <ScrollView contentContainerStyle={styles.content}>
        <View style={styles.header}>
          <Text style={styles.brand}>RotaQ</Text>
          <View style={styles.quantaBadge}>
            <Text style={styles.quantaText}>Quanta: Estavel</Text>
          </View>
        </View>

        <View style={styles.tabs}>
          {(['mapa', 'caa', 'perfil'] as Tab[]).map((t) => (
            <TouchableOpacity key={t} style={[styles.tabBtn, tab === t && styles.tabActive]} onPress={() => setTab(t)}>
              <Text style={[styles.tabTxt, tab === t && styles.tabTxtActive]}>{t.toUpperCase()}</Text>
            </TouchableOpacity>
          ))}
        </View>

        {tab === 'mapa' && (
          <View style={styles.card}>
            <Text style={styles.h1}>Rota Real via OpenStreetMap e OSRM</Text>
            <TextInput style={styles.input} value={origin} onChangeText={setOrigin} placeholder="Origem" />
            <TextInput style={styles.input} value={destination} onChangeText={setDestination} placeholder="Destino" />
            <TouchableOpacity style={styles.primaryBtn} onPress={fetchLiveRoute} disabled={loading}>
              <Text style={styles.primaryBtnText}>{loading ? 'Consultando APIs...' : 'Buscar Rota Real (OSRM)'}</Text>
            </TouchableOpacity>
            <Text style={styles.body}>{routeSummary}</Text>
          </View>
        )}

        {tab === 'caa' && (
          <View style={styles.card}>
            <Text style={styles.h1}>Cartoes CAA Offline</Text>
            <Text style={styles.body}>1. Preciso de 5 minutos em ambiente silencioso.</Text>
            <Text style={styles.body}>2. Prefiro continuar esta conversa por texto escrito.</Text>
            <Text style={styles.body}>3. O ruido ambiente esta forte agora.</Text>
          </View>
        )}

        {tab === 'perfil' && (
          <View style={styles.card}>
            <Text style={styles.h1}>Privacidade LGPD</Text>
            <Text style={styles.body}>Nenhum diagnostico clinico e armazenado. Apenas limites operacionais de conforto sensorial locais no aparelho.</Text>
          </View>
        )}
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: COLORS.bgPrimary },
  content: { padding: SPACING.cardPad, gap: SPACING.gap },
  header: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' },
  brand: { fontSize: 24, fontWeight: '700', color: COLORS.textMain },
  quantaBadge: { backgroundColor: COLORS.surfaceCard, paddingHorizontal: 12, paddingVertical: 6, borderRadius: 999, borderWidth: 1, borderColor: COLORS.borderSoft },
  quantaText: { color: COLORS.primarySage, fontWeight: '600' },
  tabs: { flexDirection: 'row', gap: 8 },
  tabBtn: { flex: 1, padding: 12, borderRadius: 10, backgroundColor: COLORS.surfaceCard, alignItems: 'center', borderWidth: 1, borderColor: COLORS.borderSoft },
  tabActive: { backgroundColor: COLORS.primarySage, borderColor: COLORS.primarySage },
  tabTxt: { color: COLORS.textMain, fontWeight: '600' },
  tabTxtActive: { color: COLORS.white },
  card: { backgroundColor: COLORS.surfaceCard, padding: SPACING.cardPad, borderRadius: SPACING.radius, borderWidth: 1, borderColor: COLORS.borderSoft, gap: 12 },
  h1: { fontSize: 18, fontWeight: '700', color: COLORS.textMain },
  body: { fontSize: 15, color: COLORS.textMuted },
  input: { borderWidth: 1, borderColor: COLORS.borderSoft, borderRadius: 10, padding: 12, backgroundColor: COLORS.white, color: COLORS.textMain },
  primaryBtn: { minHeight: SPACING.buttonHeight, backgroundColor: COLORS.primarySage, borderRadius: 12, justifyContent: 'center', alignItems: 'center' },
  primaryBtnText: { color: COLORS.white, fontWeight: '700', fontSize: 16 },
});
