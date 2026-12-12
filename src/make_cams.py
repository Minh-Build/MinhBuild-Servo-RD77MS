"""Generate P05_CamData.txt: writes cam No.1 and No.2 (stroke ratio, 256 points) to the cam open area.
Stroke ratio unit = 1e-7 %, 100 % = 1_000_000_000. Point 0 is always 0 % (not written)."""
import math

RES = 256
FULL = 1_000_000_000

def poly5(t):  # 0..1 -> 0..1, zero velocity/acceleration at both ends
    return 10 * t**3 - 15 * t**4 + 6 * t**5

def cam1(x):  # pick & place: rise 0-40 %, dwell 40-60 %, return 60-100 %
    if x <= 0.4:
        return poly5(x / 0.4)
    if x <= 0.6:
        return 1.0
    return 1.0 - poly5((x - 0.6) / 0.4)

def cam2(x):  # conveyor tracking glue head (stroke 150 mm over 300 mm conveyor)
    # 0-20 %: accelerate from 0 to conveyor speed (slope 2 = 1 mm/mm), stroke 0 -> 20 %
    if x <= 0.2:
        return 0.2 * (x / 0.2) ** 2
    # 20-60 %: synchronized with conveyor (slope 2), stroke 20 -> 100 %  (glue applied here)
    if x <= 0.6:
        return 0.2 + 2.0 * (x - 0.2)
    # 60-100 %: return to 0 with smooth stop (cubic Hermite: start slope 2, end slope 0)
    h = 0.4
    t = (x - 0.6) / h
    h00 = 2 * t**3 - 3 * t**2 + 1
    h10 = t**3 - 2 * t**2 + t
    return h00 * 1.0 + h10 * h * 2.0

def points(f):
    return [round(f(i / RES) * FULL) for i in range(1, RES + 1)]

def block(cam_no, pts):
    out = [f"; Cam No.{cam_no}: 256 stroke ratio points -> [Cd.607] (45008..), then write request [Cd.600]=3 (cam open area)"]
    out.append(f"LD M{16 + (cam_no - 1) * 2}")
    out.append(f"MOV K{cam_no} U0\\G45001")
    out.append("MOV K1 U0\\G45002")
    out.append("MOV K256 U0\\G45003")
    out.append("MOV K1 U0\\G45004")
    out.append("MOV K256 U0\\G45005")
    out.append("MOV K0 U0\\G45006")
    for i, v in enumerate(pts):
        out.append(f"DMOV K{v} U0\\G{45008 + 2 * i}")
    out.append("MOV K3 U0\\G45000")
    return out

if __name__ == "__main__":
    p1, p2 = points(cam1), points(cam2)
    assert p1[-1] == 0 and p2[-1] == 0
    print("cam2 peak %:", max(p2) / 1e7, " cam1 peak %:", max(p1) / 1e7)
    L = [
        "#",
        "# P05 cam data: cam No.1 (pick & place) and No.2 (conveyor tracking) written after power ON",
        "#",
        "; ===== P05 CAM DATA: write cam No.1 and No.2 to the cam open area after module READY =====",
        "; Step: M15 = done, M16 = write cam1, M17 = wait cam1, M18 = write cam2, M19 = wait cam2",
        "LD X0",
        "ANI M15",
        "ANI M16",
        "ANI M17",
        "ANI M18",
        "ANI M19",
        "SET M16",
    ]
    L += block(1, p1)
    L += ["LD M16", "SET M17", "RST M16",
          "; Wait until [Cd.600] returns to 0 (operation complete)",
          "LD M17", "OUT T5 K2", "LD T5", "AND= U0\\G45000 K0", "SET M18", "RST M17"]
    L += block(2, p2)
    L += ["LD M18", "SET M19", "RST M18",
          "LD M19", "OUT T6 K2", "LD T6", "AND= U0\\G45000 K0", "SET M15", "RST M19",
          "; Rewrite cams after PLC READY OFF->ON or CPU STOP->RUN (the module clears the cam open area)",
          "LDF X0", "RST M15",
          "LD SM402", "RST M15", "RST M16", "RST M17", "RST M18", "RST M19"]
    open("P05_CamData.txt", "w").write("\n".join(L) + "\n")
    # also save tables for the documentation
    with open("cam_points.csv", "w") as f:
        f.write("point,cam1_percent,cam2_percent\n0,0,0\n")
        for i, (a, b) in enumerate(zip(p1, p2), 1):
            f.write(f"{i},{a/1e7:.4f},{b/1e7:.4f}\n")
