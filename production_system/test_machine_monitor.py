from machine_monitor import MachineMonitor

# FUNGSI UNTUK TEST VALIDATE_PRODUCTION

def test_validate_production_TC1():
    machine = MachineMonitor("M1", 3)
    assert not machine.validate_production(-2, 1, 1)

def test_validate_production_TC2():
    machine = MachineMonitor("M2", 3)
    assert not machine.validate_production(2, 5, 10)

def test_validate_production_TC3():
    machine = MachineMonitor("M3", 3)
    assert not machine.validate_production(2, 0, 0)

def test_validate_production_TC4():
    machine = MachineMonitor("M4", 3)
    assert machine.validate_production(10, 1, 100) 

# FUNGSI UNTUK TEST EFFICIENCY

def test_efficiency_TC1():
    machine = MachineMonitor("M1", 5)
    assert machine.calculate_efficiency(1000, 10) == "SANGAT_BAIK"

def test_efficiency_TC2():
    machine = MachineMonitor("M2", 5)
    assert machine.calculate_efficiency(0, 0) == 0

def test_efficiency_TC3sampaiTC6():
    machine = MachineMonitor("M3", 5)
    assert machine.calculate_efficiency(0, 0) == 0
    assert machine.calculate_efficiency(20, 3) == "BAIK"
    assert machine.calculate_efficiency(25, 7) == "CUKUP"
    assert machine.calculate_efficiency(10, 9) == "BURUK"

# FUNGSI UNTUK TEST STATUS MACHINE

def test_machine_status_semuakemungkinan():
    machine = MachineMonitor("M1", 2)
    assert machine.machine_status(0) == "OPTIMAL"
    assert machine.machine_status(30) == "NORMAL"
    assert machine.machine_status(120) == "PERLU_PERHATIAN"
    assert machine.machine_status(200) == "KRITIS"

# FUNGSI UNTUK TEST RISK DETECTION

def test_risk_detection_semuakemungkinan():
    old = MachineMonitor("M1", 15)
    young = MachineMonitor("M2", 5)
    assert old.risk_detection(95, 130) == "HIGH_RISK"
    assert young.risk_detection(85, 70) == "MEDIUM_RISK"


    

