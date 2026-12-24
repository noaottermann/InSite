import axios from 'axios';
import {
  AvailableRoomsParams,
  Building,
  Campus,
  CampusDetail,
  Course,
  Floor,
  FloorDetail,
  POIFilterParams,
  PointOfInterest,
  Room,
  RoomDetail,
} from '../types/api';

const BASE_URL = process.env.EXPO_PUBLIC_API_URL || 'http://10.0.2.2:8000';

export const apiClient = axios.create({
  baseURL: BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const insiteApi = {
  getCampuses: async (): Promise<Campus[]> => {
    const { data } = await apiClient.get<Campus[]>('/campuses/');
    return data;
  },

  getCampusById: async (id: number): Promise<CampusDetail> => {
    const { data } = await apiClient.get<CampusDetail>(`/campuses/${id}`);
    return data;
  },

  getBuildings: async (campusId?: number): Promise<Building[]> => {
    const { data } = await apiClient.get<Building[]>('/buildings/', {
      params: campusId ? { campus_id: campusId } : undefined,
    });
    return data;
  },

  getBuildingById: async (id: number): Promise<Building> => {
    const { data } = await apiClient.get<Building>(`/buildings/${id}`);
    return data;
  },

  getFloorsByBuilding: async (buildingId: number): Promise<Floor[]> => {
    const { data } = await apiClient.get<Floor[]>(`/floors/building/${buildingId}`);
    return data;
  },

  getFloorById: async (floorId: number): Promise<FloorDetail> => {
    const { data } = await apiClient.get<FloorDetail>(`/floors/${floorId}`);
    return data;
  },

  getRoomsByFloor: async (floorId: number): Promise<Room[]> => {
    const { data } = await apiClient.get<Room[]>(`/rooms/floor/${floorId}`);
    return data;
  },

  getRoomById: async (roomId: number): Promise<RoomDetail> => {
    const { data } = await apiClient.get<RoomDetail>(`/rooms/${roomId}`);
    return data;
  },

  getAvailableRooms: async (params: AvailableRoomsParams): Promise<Room[]> => {
    const { data } = await apiClient.get<Room[]>('/rooms/available', { params });
    return data;
  },

  getPOIs: async (params?: POIFilterParams): Promise<PointOfInterest[]> => {
    const { data } = await apiClient.get<PointOfInterest[]>('/pois/', { params });
    return data;
  },

  getPOIById: async (poiId: number): Promise<PointOfInterest> => {
    const { data } = await apiClient.get<PointOfInterest>(`/pois/${poiId}`);
    return data;
  },

  getCoursesByRoom: async (roomId: number): Promise<Course[]> => {
    const { data } = await apiClient.get<Course[]>(`/courses/room/${roomId}`);
    return data;
  },
};