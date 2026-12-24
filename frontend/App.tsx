import React, { useEffect, useState } from 'react';
import {
  ActivityIndicator,
  Alert,
  SafeAreaView,
  ScrollView,
  StyleSheet,
  Text,
  TouchableOpacity,
  View,
} from 'react-native';
import { CampusMap } from './components/ComponentMap';
import { insiteApi } from './services/api';
import { Building, Campus, PointOfInterest } from './types/api';

export default function App() {
  const [campuses, setCampuses] = useState<Campus[]>([]);
  const [selectedCampus, setSelectedCampus] = useState<Campus | null>(null);
  const [buildings, setBuildings] = useState<Building[]>([]);
  const [pois, setPois] = useState<PointOfInterest[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadInitialData = async () => {
      try {
        const data = await insiteApi.getCampuses();
        setCampuses(data);
        if (data.length > 0) {
          setSelectedCampus(data[0]);
        }
      } catch (error) {
        console.error(error);
        Alert.alert(
          'Erreur réseau',
          "Impossible de joindre l'API FastAPI. Vérifie l'IP dans frontend/.env et que Uvicorn tourne avec --host 0.0.0.0."
        );
      } finally {
        setLoading(false);
      }
    };
    loadInitialData();
  }, []);

  useEffect(() => {
    if (!selectedCampus) return;

    const loadCampusDetails = async () => {
      try {
        const [buildingsData, poisData] = await Promise.all([
          insiteApi.getBuildings(selectedCampus.id),
          insiteApi.getPOIs({ campus_id: selectedCampus.id }),
        ]);
        setBuildings(buildingsData);
        setPois(poisData);
      } catch (error) {
        console.error('Erreur chargement détails campus:', error);
      }
    };
    loadCampusDetails();
  }, [selectedCampus]);

  if (loading) {
    return (
      <View style={styles.center}>
        <ActivityIndicator size="large" color="#2563eb" />
        <Text style={styles.loadingText}>Connexion au serveur InSite...</Text>
      </View>
    );
  }

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>InSite UHA</Text>
        <ScrollView horizontal showsHorizontalScrollIndicator={false}>
          {campuses.map((campus) => {
            const isSelected = selectedCampus?.id === campus.id;
            return (
              <TouchableOpacity
                key={campus.id}
                style={[styles.chip, isSelected && styles.chipSelected]}
                onPress={() => setSelectedCampus(campus)}
              >
                <Text style={[styles.chipText, isSelected && styles.chipTextSelected]}>
                  {campus.name}
                </Text>
              </TouchableOpacity>
            );
          })}
        </ScrollView>
      </View>

      {selectedCampus ? (
        <CampusMap
          campus={selectedCampus}
          buildings={buildings}
          pois={pois}
          onSelectBuilding={(b) =>
            Alert.alert(`${b.code} - ${b.name}`, 'Appui détecté sur ce bâtiment !')
          }
        />
      ) : (
        <View style={styles.center}>
          <Text>Aucun campus trouvé dans la base de données.</Text>
        </View>
      )}
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#fff' },
  center: { flex: 1, justifyContent: 'center', alignItems: 'center', padding: 20 },
  loadingText: { marginTop: 10, color: '#4b5563' },
  header: {
    paddingHorizontal: 16,
    paddingVertical: 10,
    backgroundColor: '#fff',
    borderBottomWidth: 1,
    borderBottomColor: '#e5e7eb',
    zIndex: 10,
  },
  title: { fontSize: 18, fontWeight: 'bold', color: '#111827', marginBottom: 8 },
  chip: {
    paddingHorizontal: 14,
    paddingVertical: 6,
    borderRadius: 20,
    backgroundColor: '#f3f4f6',
    marginRight: 8,
  },
  chipSelected: { backgroundColor: '#2563eb' },
  chipText: { color: '#374151', fontWeight: '500' },
  chipTextSelected: { color: '#fff' },
});