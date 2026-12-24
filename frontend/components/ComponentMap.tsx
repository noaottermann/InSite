import React, { useMemo } from 'react';
import { StyleSheet, View } from 'react-native';
import MapLibreGL from '@maplibre/maplibre-react-native';
import { Building, Campus, PointOfInterest } from '../types/api';

MapLibreGL.setAccessToken(null);

interface CampusMapProps {
  campus: Campus;
  buildings: Building[];
  pois: PointOfInterest[];
  onSelectBuilding: (building: Building) => void;
}

export const CampusMap: React.FC<CampusMapProps> = ({
  campus,
  buildings,
  pois,
  onSelectBuilding,
}) => {
  const buildingsGeoJSON = useMemo(
    () => ({
      type: 'FeatureCollection' as const,
      features: buildings.map((b) => ({
        type: 'Feature' as const,
        id: b.id,
        properties: {
          id: b.id,
          name: b.name,
          code: b.code,
        },
        geometry: b.geometry,
      })),
    }),
    [buildings]
  );

  return (
    <View style={styles.container}>
      <MapLibreGL.MapView
        style={styles.map}
        mapStyle="https://openfreemap.org/styles/liberty"
        logoEnabled={false}
      >
        <MapLibreGL.Camera
          zoomLevel={15.8}
          centerCoordinate={campus.center.coordinates}
          animationDuration={800}
        />

        <MapLibreGL.ShapeSource
          id="buildings-source"
          shape={buildingsGeoJSON}
          onPress={(event) => {
            const feature = event.features?.[0];
            const buildingId = feature?.properties?.id;
            if (buildingId) {
              const selected = buildings.find((b) => b.id === buildingId);
              if (selected) onSelectBuilding(selected);
            }
          }}
        >
          <MapLibreGL.FillLayer
            id="buildings-fill"
            style={{
              fillColor: '#2563eb',
              fillOpacity: 0.35,
            }}
          />
          <MapLibreGL.LineLayer
            id="buildings-outline"
            style={{
              lineColor: '#1e40af',
              lineWidth: 2,
            }}
          />
        </MapLibreGL.ShapeSource>

        {pois.map((poi) => (
          <MapLibreGL.PointAnnotation
            key={`poi-${poi.id}`}
            id={`poi-${poi.id}`}
            coordinate={poi.location.coordinates}
            title={poi.name}
          />
        ))}
      </MapLibreGL.MapView>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1 },
  map: { flex: 1 },
});