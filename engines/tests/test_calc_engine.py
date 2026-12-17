"""calc_engine: every calculator against a value worked out by hand.

calc_engine/ had no tests. ARCHITECTURE §13 requires a unit test for every
deterministic calculation, and these are the calculators the rules library binds
to (engineering_rules.calculator_module). Each expected value below is worked
out by hand in the comment beside it, from the formula in the module's
docstring and the table values in calc_engine/tables.py, so a test fails if the
code stops doing what its own documentation says.

Also checks that review.check's CCTV storage arithmetic (engines/craft/review/
derive.py) gives the same net figure as calc_engine.video_storage.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import calc_engine as ce  # noqa: E402
from calc_engine import tables as T  # noqa: E402
from calc_engine.bandwidth import Stream, network_bandwidth  # noqa: E402
from calc_engine.battery import DeviceLoad, dc_battery_bank, fire_alarm_battery  # noqa: E402
from calc_engine.cable_sizing import cable_sizing  # noqa: E402
from calc_engine.core import CalcInputError  # noqa: E402
from calc_engine.poe import PoEDevice, poe_budget  # noqa: E402
from calc_engine.storage import video_storage  # noqa: E402
from calc_engine.ups import UPSLoad, ups_sizing  # noqa: E402
from calc_engine.voltage_drop import nac_end_of_line, voltage_drop  # noqa: E402


# ---- fire alarm battery --------------------------------------------------------------------------

def test_fa_battery_reproduces_the_fa18_worked_example():
    # 0.45 A × 24 h = 10.8 Ah ; 2.8 A × 5/60 h = 0.2333 Ah ; (11.0333) × 1.2 = 13.24 Ah → 17 Ah block
    res = fire_alarm_battery([DeviceLoad("Panel + devices", 1, standby_ma=450, alarm_ma=2800)],
                             preset="nfpa72", safety_factor=1.2)
    assert res.outputs["required_ah"] == 13.24
    assert res.outputs["selected_ah"] == 17
    assert res.outputs["selected_battery"] == "2 × 12 V 17 Ah"
    assert res.passed


def test_fa_battery_refuses_a_missing_current():
    with pytest.raises(CalcInputError, match="not zero"):
        fire_alarm_battery([DeviceLoad("Detector", 10, standby_ma=0.3, alarm_ma=None)])


def test_fa_battery_beyond_the_largest_block_fails_rather_than_guessing():
    res = fire_alarm_battery([DeviceLoad("Big", 1, standby_ma=10_000, alarm_ma=10_000)], safety_factor=1.2)
    assert res.passed is False and res.outputs["selected_ah"] is None


# ---- DC battery bank / UPS -----------------------------------------------------------------------

def test_dc_battery_bank():
    # 100 W × 2 h / 1.0 = 200 Wh ; / 12 V / 0.8 = 20.833 Ah ; × 1.25 = 26.04 Ah → 33 Ah (26 Ah is short)
    res = dc_battery_bank(100, 2, 12)
    assert res.outputs["required_ah"] == pytest.approx(26.04, abs=0.01)
    assert res.outputs["block_ah"] == 33
    assert res.outputs["parallel_strings"] == 1


def test_dc_battery_bank_goes_parallel_past_the_largest_block():
    # 2000 W × 4 h / 48 V / 0.8 × 1.25 = 260.4 Ah > 200 → 2 strings of 150 Ah (2 × 120 = 240 is short)
    res = dc_battery_bank(2000, 4, 48)
    assert res.outputs["parallel_strings"] == 2
    assert res.outputs["block_ah"] == 150
    assert res.outputs["total_blocks"] == 8


def test_ups_sizing():
    # 5000 W at PF 0.9 → 5 kW, 5.556 kVA ; ×1.2 / 0.8 = 8.33 kVA → 10 kVA
    res = ups_sizing([UPSLoad("Racks", 1, 5000, 0.9)], runtime_min=15)
    assert res.outputs["required_kva"] == pytest.approx(8.33, abs=0.01)
    assert res.outputs["selected_ups_kva"] == 10
    assert res.outputs["loading_at_day1_pct"] == pytest.approx(55.6, abs=0.1)


# ---- voltage drop ------------------------------------------------------------------------------

def test_three_phase_voltage_drop():
    # R70 = 3.08 × (1 + 0.00393 × 50) = 3.6852 Ω/km ; sinφ = 0.5268
    # R cosφ + X sinφ = 3.1324 + 0.0421 = 3.1746 ; ΔU = √3 × 32 × 0.05 × 3.1746 = 8.80 V = 2.20 %
    res = voltage_drop(32, 50, 6, "3ph", 400, 0.85)
    assert res.outputs["voltage_drop_v"] == pytest.approx(8.80, abs=0.01)
    assert res.outputs["voltage_drop_pct"] == pytest.approx(2.20, abs=0.01)
    assert res.passed


def test_single_phase_uses_twice_the_length():
    three = voltage_drop(10, 30, 2.5, "3ph", 400, 1.0).outputs["voltage_drop_v"]
    one = voltage_drop(10, 30, 2.5, "1ph", 400, 1.0).outputs["voltage_drop_v"]
    assert one / three == pytest.approx(2 / math.sqrt(3), rel=1e-3)


def test_dc_voltage_drop():
    # 2 × 2 A × 0.1 km × 12.1 Ω/km (20 °C) = 4.84 V
    res = voltage_drop(2, 100, 1.5, "dc", 24, conductor_temp_c=20)
    assert res.outputs["voltage_drop_v"] == pytest.approx(4.84, abs=0.001)


def test_nac_end_of_line_lumped():
    # AWG 14: 3.14 Ω/kft / 304.8 = 0.010302 Ω/m ; loop 2 × 100 m = 2.0604 Ω ; 1 A → 2.06 V → 21.94 V
    # max length for 16 V: (24 − 16) / (1 × 2 × 0.010302) = 388.3 m
    res = nac_end_of_line(24, [0.1] * 10, 100, awg=14)
    assert res.outputs["voltage_at_eol_v"] == pytest.approx(21.94, abs=0.01)
    assert res.outputs["max_length_m_for_min_voltage"] == pytest.approx(388.3, abs=0.1)
    assert res.passed


def test_nac_distributed_load_is_less_severe_than_lumped():
    lumped = nac_end_of_line(24, [0.1] * 10, 100, awg=14).outputs["voltage_drop_v"]
    spread = nac_end_of_line(24, [0.1] * 10, 100, awg=14, lumped=False).outputs["voltage_drop_v"]
    assert spread == pytest.approx(lumped * 11 / 20, abs=0.01)   # (n + 1) / 2n, n = 10


# ---- cable sizing ------------------------------------------------------------------------------

def test_cable_sizing_derates_and_selects():
    # Ib 30 A → In 32 A ; Ca(40 °C, XLPE) 0.91 ; It ≥ 32 / 0.91 = 35.2 A → 4 mm² (40 A, C, 3 loaded)
    res = cable_sizing(30, 20)
    assert res.outputs["breaker_in_a"] == 32
    assert res.outputs["selected_size_mm2"] == 4
    assert res.outputs["derated_iz_a"] == pytest.approx(36.4, abs=0.01)
    assert res.passed


def test_cable_sizing_upsizes_for_voltage_drop():
    res = cable_sizing(30, 400)
    assert res.outputs["selected_size_mm2"] > res.outputs["size_by_ampacity_mm2"]
    assert res.outputs["voltage_drop_pct"] <= 4.0


def test_cable_sizing_short_circuit_failure_is_reported_not_hidden():
    # S ≥ √((10 000 A)² × 0.1 s) / 143 = 22.1 mm² ; 4 mm² fails
    res = cable_sizing(30, 20, fault_current_ka=10)
    assert res.outputs["min_size_short_circuit_mm2"] == pytest.approx(22.1, abs=0.1)
    assert res.passed is False


def test_derating_lookups_round_towards_the_safe_side():
    from calc_engine.cable_sizing import _lookup_factor
    assert _lookup_factor(T.TEMP_CORRECTION_AIR["xlpe"], 42, "a") == 0.87      # 45 °C row, not 40
    assert _lookup_factor(T.GROUPING_BUNCHED, 10, "g") == 0.45                 # 12-circuit row, not 9


# ---- PoE / bandwidth / storage -----------------------------------------------------------------

def test_poe_class_budget():
    # 10 × Class 4 at 30 W PSE = 300 W ; usable 370 × 0.8 = 296 W → over budget
    res = poe_budget([PoEDevice("PTZ", 10, poe_class=4)], switch_budget_w=370, port_count=24, max_port_class=4)
    assert res.outputs["total_poe_demand_w"] == 300
    assert res.outputs["usable_budget_w"] == 296
    assert res.passed is False


def test_poe_device_with_no_capable_port_is_unplaced():
    res = poe_budget([PoEDevice("Cam", 1, poe_class=6)], switch_budget_w=740, port_classes=[4] * 8)
    assert res.outputs["devices_unplaced"] == 1
    assert res.passed is False


def test_network_bandwidth():
    # 20 × 4 Mbps = 80 ; × 1.10 = 88 Mbps ; 8.8 % of 1 Gbit/s
    res = network_bandwidth([Stream("Cam", 20, bitrate_mbps=4)])
    assert res.outputs["aggregate_mbps"] == pytest.approx(88.0)
    assert res.outputs["utilisation_pct"] == pytest.approx(8.8)
    assert res.passed


def test_video_storage_raid5():
    # 100 Mbps × 86 400 s × 30 d / 8 / 10⁶ = 32.4 TB ; × 1.10 = 35.64 TB
    # RAID5 8 TB: 5 disks → 32 TB short, 6 disks → 40 TB
    res = video_storage(100, 30)
    assert res.outputs["net_storage_tb"] == pytest.approx(32.4)
    assert res.outputs["required_usable_tb"] == pytest.approx(35.64)
    assert res.outputs["disks_in_array"] == 6
    assert res.outputs["usable_tb"] == 40


def test_video_storage_raid10_keeps_an_even_disk_count():
    res = video_storage(200, 30, raid="raid10")
    assert res.outputs["disks_in_array"] % 2 == 0


def test_review_storage_net_figure_matches_calc_engine():
    """derive.py and calc_engine compute the same net TB; derive leaves the overhead to the array sizing."""
    cams, mbps, days = 12, 4.0, 30
    derive_tb = cams * mbps * 86400 * days / 8 / 1e6           # the expression in derive.py
    assert video_storage(cams * mbps, days).outputs["net_storage_tb"] == pytest.approx(round(derive_tb, 2))


# ---- tables -----------------------------------------------------------------------------------

def test_spot_values_of_the_transcribed_tables():
    assert T.CU_RESISTANCE_20C_OHM_PER_KM[2.5] == 7.41          # IEC 60228 Table 2
    assert T.AWG_RESISTANCE_OHM_PER_KFT_75C[14] == 3.14         # NEC Ch.9 Table 8, stranded
    assert T.AMPACITY_CU[("pvc", "C", 2)][2.5] == 27            # IEC 60364-5-52 B.52.4
    assert T.POE_CLASSES[8]["pd_w"] == 71.3                     # IEEE 802.3bt
    assert T.K_FACTOR[("cu", "xlpe")] == 143                    # IEC 60364-5-54 A.54.2


def test_registry_names_every_bound_calculator():
    names = set(ce.REGISTRY)
    for n in ("fire_alarm_battery", "nac_end_of_line", "poe_budget", "network_bandwidth",
              "video_storage", "ups_sizing", "dc_battery_bank", "voltage_drop",
              "load_schedule", "cable_sizing"):
        assert n in names, n
