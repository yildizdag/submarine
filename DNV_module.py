import numpy as np
import math

# Nominal Diving Depth (NDD)
NDD = 200.0
# Nominal Diving Pressure (NDP-bar)                                 
NDP = NDD * 0.101
print("NDP =", NDP, 'bar')
#
# S1 and S2
if NDP < 5.0:
    NDP = 5.0
# S1 calculation
elif 5.0 <= NDP <= 30.0:
    S1 = 3.0/NDP + 1.1
else:
    S1_values = [1.70, 1.40, 1.25, 1.20, 1.20, 1.20, 1.20]
    S1 = interpolate([5.0, 10.0, 20.0, 30.0, 40.0, 50.0, 60.0], S1_values, NDP)
#
# S2 calculation
if 5.0 <= NDP <= 60.0:
    S2 = 8.0/NDP+1.6
else:
    S2_values = [3.20, 2.40, 2.00, 1.87, 1.80, 1.76, 1.73]
    S2 = interpolate([5.0, 10.0, 20.0, 30.0, 40.0, 50.0, 60.0], S2_values, NDP)
#
print(f"S1 = {S1:.4f}")                     # Safety factor 1
print(f"S2 = {S2:.4f}")                     # Safety factor 2
#
# TDP and CDP calculation
TDP = NDP*S1                       # Test diving pressure (bar)
TDD = TDP/0.101                    # Test diving depth (m)
CDP = NDP*S2                       # Collapse diving pressure (bar)
CDD = CDP/0.101                    # Collapse diving depth (m)
#
print("TDP =", TDP, 'bar')
print("TDD =", TDD, 'm')
print("CDP =", CDP, 'bar')
print("CDD =", CDD, 'm')
#
# MAIN PARAMETERS
#
inner = 1                            # 1:Inner Stiffeners  0:Outer Stiffeners 
Rm = 8000.0                          # Ortalama yarıçap değeri (mm)
Lcyl = 80000.0                       # Silindirik Kabuk Uzunluğu (Depth) (mm)
sh  = 20.0                          # Mukavim tekne kabuk kalınlığı(mm)
hw = 60.0                            # Kemere yüksekliği (mm)
bf = 40.0                          # Alın laması genişliği (mm)
sw = 10.0                          # Kemere kalınlığı (mm)
sf = 10.0                          # Alın laması kalınlığı(mm)
Ri = Rm-sh/2.0                      # Silindirik Kabuğun İç Yarıçapı (mm)
Ro = Rm+sh/2.0                      # Silindirik Kabuğun Dış Yarıçapı (mm)
v = 0.3                            # Poisson oranı    
LF = 500.0                           # Kemereler arası mesafe (mm)
Aw = hw * sw                       # Cross sectional area of the web (mm2)
Af = bf * sf                       # Cross sectional area of the flange (Faceplate) (mm2)
AF = Af + Aw                       # Cross sectional area of the frame (mm2)
if inner == 1:
    Rs = Ri - ((Aw * hw/2.0)+Af*(hw+sf/2.0))/AF
    Rf = Ri - hw - sf
else:
    Rs = Ro + ((Aw * hw/2.0)+Af*(hw+sf/2.0))/AF
    Rf = Ro + hw + sf
#################
# TO BE CHECKED
Da = 0                             # Outside diameter of the dished end (mm)
hwD = hw                           # Deep Web width (mm)
swD = sw                           # Deep Web thickness (mm)
bfD = bf                           # Deep Web Flange width (mm)
sfD = sf                           # Deep Web Flange Thickness (mm)
e1_ = Rs - Ro                      # Distance from the centroid of the frame or web frame (mm)
e2_ = hw + sf - e1_                # Effective length of shell to the furthest surface of flange (mm)
LD = Lcyl                          # Effective Length Of Cylindericel Shell (mm)
LB = Lcyl                          # Bulkhead Spacing (mm)
##################
# Material Properties
# and Permissible Stresses (Steel)
A = 2.7                                     # Safety factor for ferritic steel
B = 1.7                                     # Safety factor for ferritic steel
B_ = 1.1                                    # Safety factor for ferritic steel
B_2 = 1.0                                   # Safety factor for ferritic steel
R_m20 = 334                                 # Minimum tensiel strength (MPa)
yst = 345                                   # Yield strength (MPa)
E = 2.06e5                                  # Young's modulus (MPa)
R_eHt = yst                                 # Yield point
NN = np.array([R_m20 / A, R_eHt / B])
sig_permNDP = min(NN)                       # For the nominal diving pressure
sig_permTDP = R_eHt / B_                    # For the test diving pressure
sig_permCDP = R_eHt / B_2                   # For the collapse diving pressure
