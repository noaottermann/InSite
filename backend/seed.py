from datetime import datetime, timedelta, timezone
from fastapi import HTTPException

from app.core.database import SessionLocal
from app.schemas import (
    CampusCreate,
    BuildingCreate,
    FloorCreate,
    RoomCreate,
    RoomType,
    PointOfInterestCreate,
    PointOfInterestCategory,
    CourseCreate,
)
from app.services.campus_service import CampusService
from app.services.building_service import BuildingService
from app.services.floor_service import FloorService
from app.services.room_service import RoomService
from app.services.point_of_interest_service import PointOfInterestService
from app.services.course_service import CourseService


def get_or_create(create_fn, get_existing_fn):
    try:
        return create_fn()
    except HTTPException as e:
        if e.status_code == 400:
            return get_existing_fn()
        raise


def seed_database() -> None:
    db = SessionLocal()
    try:
        print("Démarrage du peuplement via les Services InSite...")

        campus_service = CampusService(db)
        building_service = BuildingService(db)
        floor_service = FloorService(db)
        room_service = RoomService(db)
        poi_service = PointOfInterestService(db)
        course_service = CourseService(db)

        illberg = get_or_create(
            lambda: campus_service.create_campus(
                CampusCreate(
                    name="Campus Illberg",
                    city="Mulhouse",
                    center=[7.3095, 47.7295],
                )
            ),
            lambda: campus_service.campus_repo.get_by_name("Campus Illberg"),
        )

        get_or_create(
            lambda: campus_service.create_campus(
                CampusCreate(
                    name="Campus Grillenbreit",
                    city="Colmar",
                    center=[7.3508, 48.0744],
                )
            ),
            lambda: campus_service.campus_repo.get_by_name("Campus Grillenbreit"),
        )
        print("Campus initialisés.")

        fst = get_or_create(
            lambda: building_service.create_building(
                BuildingCreate(
                    name="Faculté des Sciences et Techniques",
                    code="FST",
                    campus_id=illberg.id,
                    geometry=[
                        [
                            [7.3088, 47.7302],
                            [7.3098, 47.7302],
                            [7.3098, 47.7296],
                            [7.3088, 47.7296],
                            [7.3088, 47.7302],
                        ]
                    ],
                )
            ),
            lambda: building_service.building_repo.get_by_code_and_campus("FST", illberg.id),
        )

        get_or_create(
            lambda: building_service.create_building(
                BuildingCreate(
                    name="École Nationale Supérieure d'Ingénieurs Sud-Alsace",
                    code="ENSISA",
                    campus_id=illberg.id,
                    geometry=[
                        [
                            [7.3102, 47.7292],
                            [7.3112, 47.7292],
                            [7.3112, 47.7286],
                            [7.3102, 47.7286],
                            [7.3102, 47.7292],
                        ]
                    ],
                )
            ),
            lambda: building_service.building_repo.get_by_code_and_campus("ENSISA", illberg.id),
        )
        print("Bâtiments initialisés.")

        rdc_fst = get_or_create(
            lambda: floor_service.create_floor(
                FloorCreate(
                    level=0,
                    name="Rez-de-chaussée",
                    svg_plan_url="/plans/fst_rdc.svg",
                    building_id=fst.id,
                )
            ),
            lambda: floor_service.floor_repo.get_by_level_and_building(0, fst.id),
        )

        etage1_fst = get_or_create(
            lambda: floor_service.create_floor(
                FloorCreate(
                    level=1,
                    name="1er étage",
                    svg_plan_url="/plans/fst_etage1.svg",
                    building_id=fst.id,
                )
            ),
            lambda: floor_service.floor_repo.get_by_level_and_building(1, fst.id),
        )
        print("Étages initialisés.")

        rooms_to_seed = [
            RoomCreate(
                name="Amphi Schutzenberger",
                room_type=RoomType.AMPHITHEATRE,
                capacity=200,
                equipments=["videoprojecteur", "micro", "tableau_noir"],
                svg_element_id="room_amphi_schutz",
                floor_id=rdc_fst.id,
            ),
            RoomCreate(
                name="Salle E004",
                room_type=RoomType.TD,
                capacity=35,
                equipments=["videoprojecteur", "tableau_blanc"],
                svg_element_id="room_e004",
                floor_id=rdc_fst.id,
            ),
            RoomCreate(
                name="Salle Info E102",
                room_type=RoomType.TP,
                capacity=24,
                equipments=["pc_linux", "videoprojecteur", "tableau_blanc"],
                svg_element_id="room_e102",
                floor_id=etage1_fst.id,
            ),
            RoomCreate(
                name="Box Travail E105",
                room_type=RoomType.STUDY_ROOM,
                capacity=8,
                equipments=["ecran_partage", "tableau_blanc"],
                svg_element_id="room_e105",
                floor_id=etage1_fst.id,
            ),
        ]

        created_rooms = {}
        for r_schema in rooms_to_seed:
            room = get_or_create(
                lambda s=r_schema: room_service.create_room(s),
                lambda s=r_schema: room_service.room_repo.get_by_name_and_floor(s.name, s.floor_id),
            )
            created_rooms[r_schema.name] = room
        print("Salles initialisées.")
        
        pois_to_seed = [
            PointOfInterestCreate(
                name="Bibliothèque Universitaire Illberg",
                category=PointOfInterestCategory.LIBRARY,
                longitude=7.3118,
                latitude=47.7310,
                campus_id=illberg.id,
            ),
            PointOfInterestCreate(
                name="Restaurant Universitaire Illberg",
                category=PointOfInterestCategory.CAFETERIA,
                longitude=7.3075,
                latitude=47.7305,
                campus_id=illberg.id,
            ),
            PointOfInterestCreate(
                name="Distributeur Hall FST",
                category=PointOfInterestCategory.VENDING_MACHINE,
                longitude=7.3092,
                latitude=47.7299,
                campus_id=illberg.id,
                building_id=fst.id,
            ),
        ]

        for p_schema in pois_to_seed:
            try:
                poi_service.create_point_of_interest(p_schema)
            except HTTPException:
                pass
        print("Points d'intérêt initialisés.")

        now = datetime.now(timezone.utc)
        courses_to_seed = [
            CourseCreate(
                external_id="SEED-ADE-001",
                title="Algorithmique et Structures de Données",
                teacher="M. Meyer",
                start_time=now - timedelta(minutes=30),
                end_time=now + timedelta(minutes=90),
                room_id=created_rooms["Salle E004"].id,
            ),
            CourseCreate(
                external_id="SEED-ADE-002",
                title="Bases de Données Spatiales PostGIS",
                teacher="Mme Weber",
                start_time=now + timedelta(hours=4),
                end_time=now + timedelta(hours=6),
                room_id=created_rooms["Salle Info E102"].id,
            ),
        ]

        for c_schema in courses_to_seed:
            get_or_create(
                lambda s=c_schema: course_service.create_course(s),
                lambda s=c_schema: course_service.course_repo.get_by_external_id(s.external_id),
            )
        print("Cours initialisés.")
        print("Peuplement terminé avec succès !")

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()