
"""
DriftBot Research Dataset
Source: Trisha Thakur's NASA FoilSim study

These are reported observations, not full-vehicle
experimental measurements.
"""

FOILSIM_RESULTS = [
    {
        "configuration": "EV Stability",
        "category": "Electric Vehicle",
        "aoa": 0.5,
        "camber": -6.0,
        "lift_lbs": -1600,
        "drag_lbs": 145,
        "reported_ld": 11.03
    },
    {
        "configuration": "EV Braking Mode",
        "category": "Electric Vehicle",
        "aoa": 3.5,
        "camber": -8.5,
        "lift_lbs": -1900,
        "drag_lbs": 195,
        "reported_ld": 9.74
    },
    {
        "configuration": "Racecar DRS",
        "category": "Road-Legal Racecar",
        "aoa": 5.0,
        "camber": -5.5,
        "lift_lbs": -178,
        "drag_lbs": 87,
        "reported_ld": 2.05
    },
    {
        "configuration": "Road Car Open Flap",
        "category": "Road-Legal Racecar",
        "aoa": 1.0,
        "camber": -3.0,
        "lift_lbs": -70,
        "drag_lbs": 42,
        "reported_ld": 1.67
    },
    {
        "configuration": "Motorcycle DRS Open",
        "category": "Motorcycle",
        "aoa": 0.5,
        "camber": -1.0,
        "lift_lbs": -19,
        "drag_lbs": 3,
        "reported_ld": 6.33
    }
]

DRS_MODE_RESULTS = [
    {
        "mode": "High Downforce",
        "lift_lbs": -1538,
        "drag_lbs": 140,
        "camber": -5.5,
        "wing_area_sqft": 100
    },
    {
        "mode": "Neutral",
        "lift_lbs": -178,
        "drag_lbs": 87,
        "camber": -5.5,
        "wing_area_sqft": 100
    },
    {
        "mode": "DRS Open",
        "lift_lbs": -19,
        "drag_lbs": 3,
        "camber": -1.0,
        "wing_area_sqft": 10.8
    }
]

# Study conditions
STUDY_SPEED_MPH = 100
STUDY_ALTITUDE_FT = 0
AIR_DENSITY_KG_M3 = 1.225

# Reference areas reported in the study
CAR_WING_AREA_SQFT = 100
MOTORCYCLE_WING_AREA_SQFT = 10.8

DATA_SOURCE = "NASA FoilSim observations recorded by Trisha Thakur"
