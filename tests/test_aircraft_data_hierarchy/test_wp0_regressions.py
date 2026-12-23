"""WP-0 regression tests verifying P0 bug fixes, namespace hygiene, and Pydantic v2 compliance."""

import pytest
from pydantic import ValidationError

from aircraft_data_hierarchy import (
    Behavior,
    CommonBaseModel,
    Metadata,
    Requirements,
)
from aircraft_data_hierarchy.behavior import (
    CommonBaseModel as BehaviorCommonBaseModel,
    Function,
    FunctionDefn,
    GriddedTableRef,
    IndependentVarPts,
    IndependentVarRef,
    Metadata as BehaviorMetadata,
    NormalPDF,
    Uncertainty,
    UncertaintyEffect,
    UngriddedTableRef,
    UniformPDF,
)
from aircraft_data_hierarchy.work_breakdown_structure.airframe.airframe_geometry import (
    Geometry,
    Loft,
    Point,
    Polyline,
    ReferenceAxis,
    Spline,
)
from aircraft_data_hierarchy.work_breakdown_structure.airframe.airframe_parameters import (
    FlapType,
    FlightConditions,
)
from aircraft_data_hierarchy.work_breakdown_structure.propulsion.propulsion_cycle import (
    Combustor,
    Inlet,
)
from aircraft_data_hierarchy.work_breakdown_structure.systems import (
    CoolingRequirements,
    DataSignal,
    FunctionalBlock,
    PhysicalCharacteristics,
    PowerRequirements,
    SignalDirection,
    SignalType,
    SystemAttributes,
    VehicleSystem,
    create_system_attribute_tables,
    create_system_diagram,
)


def test_unified_base_model_and_metadata():
    assert BehaviorCommonBaseModel is CommonBaseModel
    assert BehaviorMetadata is Metadata
    assert issubclass(Behavior, CommonBaseModel)


def test_common_base_model_alias_resolution_and_deep_copy():
    m = CommonBaseModel()
    m.create_node("root.a", {"items": [1, 2]})
    m.create_node("root.b", {"items": [3]})
    m.link_nodes("root.b", "root.a")
    assert m.get_node("root.b") == {"items": [1, 2]}

    m.copy_node("root.a", "root.c")
    m.get_node("root.c")["items"].append(99)
    assert m.get_node("root.a")["items"] == [1, 2]

    results = m.search_nodes({"items": [1, 2]})
    assert all(not r["_path"].startswith(".") for r in results)


def test_requirements_empty_string_raises_validation_error_not_attribute_error():
    with pytest.raises(ValidationError):
        Requirements(name="   ", description="valid")


def test_behavior_mutual_exclusivity_validators():
    with pytest.raises(ValidationError):
        Uncertainty(
            effect=UncertaintyEffect.ADDITIVE,
            normal_pdf=NormalPDF(num_sigmas=3.0),
            uniform_pdf=UniformPDF(bounds=[]),
        )

    with pytest.raises(ValidationError):
        FunctionDefn(
            gridded_table_ref=GriddedTableRef(gt_id="gt1"),
            ungridded_table_ref=UngriddedTableRef(ut_id="ut1"),
        )

    with pytest.raises(ValidationError):
        Function(
            name="mixed",
            independent_var_pts=[IndependentVarPts(var_id="v1", value="0 1")],
            independent_var_ref=[IndependentVarRef(var_id="v1")],
        )


def test_spline_validates_points_against_degree():
    pts = [Point(x=float(i), y=0.0, z=0.0) for i in range(4)]
    assert len(Spline(points=pts, degree=3).points) == 4
    with pytest.raises(ValidationError):
        Spline(points=pts, degree=4)


def test_polyline_simplify_3d_xz_plane():
    pts = [
        Point(x=0.0, y=0.0, z=0.0),
        Point(x=0.5, y=0.0, z=1.0),
        Point(x=1.0, y=0.0, z=0.0),
    ]
    simplified = Polyline(points=pts).simplify(tolerance=0.1)
    assert len(simplified.points) == 3


def test_loft_single_sample_no_zero_division():
    pts1 = [Point(x=float(i), y=0.0, z=0.0) for i in range(4)]
    pts2 = [Point(x=float(i), y=0.0, z=1.0) for i in range(4)]
    loft = Loft(splines=[Spline(points=pts1, degree=3), Spline(points=pts2, degree=3)], num_samples=1)
    assert len(loft.calculate_surface()) == 4


def test_reference_axis_and_geometry_defaults():
    ReferenceAxis.clear_registry()
    try:
        pts = [Point(x=0.0, y=0.0, z=0.0), Point(x=1.0, y=0.0, z=0.0)]
        base = ReferenceAxis(name="fuselage_axis", points=pts)
        child = ReferenceAxis(name="wing_axis", points=pts, relative_to="fuselage_axis")
        assert child.relative_to == "fuselage_axis"
        assert base.name in ReferenceAxis._registry
        with pytest.raises(ValidationError):
            ReferenceAxis(name="bad_axis", points=pts, relative_to="missing_axis")

        geom = Geometry()
        assert geom.point is None
    finally:
        ReferenceAxis.clear_registry()


def test_airframe_parameters_fixes():
    fc = FlightConditions()
    assert fc.supersonic_mach == 1.4
    assert FlapType.TRIPLE != FlapType.NONE


def test_propulsion_element_allows_none_fuel_type():
    inlet = Inlet(name="inlet", type="inlet", fuel_type=None)
    assert inlet.fuel_type is None
    comb = Combustor(name="burner", type="comb", fuel_type="Jet-A(g)")
    assert comb.fuel_type == "Jet-A(g)"


def test_systems_diagrams_with_vehicle_system():
    sys_obj = VehicleSystem(
        wbs_id="1.3.2",
        mil_std_881f_reference="1.3.2",
        name="Electrical Power",
        attributes=SystemAttributes(
            functional_blocks=[
                FunctionalBlock(block_id="B1", name="Gen", description="Generator"),
                FunctionalBlock(block_id="B2", name="Bus", description="Main Bus"),
            ],
            data_signals=[
                DataSignal(
                    name="Power",
                    type=SignalType.ANALOG,
                    direction=SignalDirection.OUTPUT,
                    source="B1",
                    destination="B2",
                    description="AC Power",
                )
            ],
            physical_characteristics=PhysicalCharacteristics(
                weight=50.0,
                dimensions={"length": 1.0, "width": 0.5, "height": 0.4},
                volume=0.2,
                center_of_gravity={"x": 1.0, "y": 0.0, "z": 0.0},
            ),
            cooling_requirements=CoolingRequirements(
                method="Air", heat_dissipation=200.0, max_operating_temperature=85.0
            ),
            power_requirements=PowerRequirements(
                voltage=115.0,
                current=10.0,
                frequency=400.0,
                power_type="AC",
                peak_power=1500.0,
                average_power=1150.0,
            ),
        ),
        components=["1.3.2.1"],
    )
    dot = create_system_diagram(sys_obj)
    assert "B1" in dot.source
    tables = create_system_attribute_tables(sys_obj)
    assert len(tables) == 3
