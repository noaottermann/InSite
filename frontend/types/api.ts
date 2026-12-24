// PostGIS / GeoJSON (SRID 4326)
export interface GeoJSONPoint {
  type: 'Point';
  coordinates: [number, number]; // [longitude, latitude]
}

export interface GeoJSONPolygon {
  type: 'Polygon';
  coordinates: number[][][]; // [[[lon, lat], [lon, lat], ...]]
}

export interface Campus {
  id: number;
  name: string;
  city: string;
  center: GeoJSONPoint;
}

export interface CampusDetail extends Campus {
  buildings: Building[];
}

export interface Building {
  id: number;
  campus_id: number;
  name: string;
  code: string;
  geometry: GeoJSONPolygon;
}

export interface Floor {
  id: number;
  building_id: number;
  level: number;
  name: string;
  svg_plan_url?: string | null;
}

export interface FloorDetail extends Floor {
  rooms: Room[];
}

export interface Room {
  id: number;
  floor_id: number;
  name: string;
  capacity: number;
  room_type?: string | null;
  svg_element_id?: string | null;
}

export interface RoomDetail extends Room {
  courses: Course[];
}

export interface PointOfInterest {
  id: number;
  campus_id: number;
  name: string;
  category: string;
  description?: string | null;
  location: GeoJSONPoint;
}

export interface Course {
  id: number;
  room_id: number;
  title: string;
  teacher?: string | null;
  group_name?: string | null;
  start_time: string; // ISO 8601 UTC
  end_time: string;   // ISO 8601 UTC
  external_id?: string | null;
}

// Requests parameters
export interface AvailableRoomsParams {
  start_time: string; // use date.toISOString()
  end_time: string;   // use date.toISOString()
  campus_id?: number;
  building_id?: number;
  min_capacity?: number;
}

export interface POIFilterParams {
  campus_id?: number;
  category?: string;
}