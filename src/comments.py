"""Device comments (English) for the Servo2Axis_RD77MS project. Output: ranges of consecutive devices."""
C = {
 # --- system / commands
 "M0": "System ready (READY, sync, servo ON)", "M1": "All axes standby (no BUSY)", "M2": "Error on any axis",
 "M5": "Stop all in progress", "M7": "JOG allowed axis1", "M8": "JOG allowed axis2/3",
 "M10": "CMD Servo ON (keep ON)", "M11": "CMD Error reset (pulse)", "M12": "CMD Stop all axes", "M13": "CMD Home all (data set)",
 "M15": "Cam data written", "M16": "Cam1 write step", "M17": "Cam1 wait step", "M18": "Cam2 write step", "M19": "Cam2 wait step",
 "M20": "CMD JOG axis1 FWD", "M21": "CMD JOG axis1 RVS", "M22": "CMD JOG axis2 FWD", "M23": "CMD JOG axis2 RVS",
 "M24": "CMD JOG axis3 FWD", "M25": "CMD JOG axis3 RVS",
 "M30": "CMD Lesson start (D0)", "M31": "CMD Lesson stop",
 "M40": "Lesson running",
 "M50": "Axis1 positioning start request", "M51": "Axis2 positioning start request", "M52": "Axis3 positioning start request",
 "M60": "Axis1 JOG FWD output", "M61": "Axis1 JOG RVS output", "M62": "Axis2 JOG FWD output", "M63": "Axis2 JOG RVS output",
 "M64": "Axis3 JOG FWD output", "M65": "Axis3 JOG RVS output",
 # --- lessons
 "M100": "L1 Simultaneous start active", "M101": "L1 Moving", "M102": "L1 Direction (OFF go/ON back)",
 "M200": "L2 Interpolation active", "M201": "L2 Moving",
 "M300": "L3 Gantry active", "M301": "CMD L3 Gantry to 100 mm", "M302": "CMD L3 Gantry to 0 mm",
 "M303": "L3 Sync start requested", "M304": "L3 Axis2 synchronized", "M305": "L3 Gantry deviation alarm",
 "M400": "L4 Electronic gear active", "M401": "CMD L4 Master run", "M402": "CMD L4 Axis2 clutch ON",
 "M403": "L4 Sync start requested", "M404": "L4 Slaves synchronized", "M406": "L4 Master JOG output",
 "M500": "L5 Electronic cam active", "M501": "CMD L5 Master run",
 "M503": "L5 Sync start requested", "M504": "L5 Slaves synchronized", "M506": "L5 Master JOG output",
 "M600": "L6 Conveyor tracking active", "M601": "CMD L6 Conveyor run", "M602": "CMD L6 Simulated sensor",
 "M603": "L6 Sync start requested", "M604": "L6 Head synchronized", "M606": "L6 Conveyor JOG output",
 "M607": "L6 Clutch command pulse", "M608": "L6 Clutch ON (Md.420)", "M610": "L6 Glue gun ON",
 # --- data
 "D0": "Lesson No. select (1..6)", "D1": "Active lesson No.",
 "D20": "JOG speed [0.01mm/min] 32bit", "D24": "Master speed L4/L5 32bit", "D26": "Conveyor speed L6 32bit",
 "D50": "Axis1 start No.", "D51": "Axis2 start No.", "D52": "Axis3 start No.",
 "D100": "Axis1 command pos [0.1um] 32bit", "D102": "Axis2 command pos 32bit", "D104": "Axis3 command pos 32bit",
 "D120": "Axis1 error code", "D121": "Axis2 error code", "D122": "Axis3 error code",
 "D130": "Axis1 operation status", "D131": "Axis2 operation status", "D132": "Axis3 operation status",
 "D140": "L3 Axis1 actual pos", "D142": "L3 Axis2 actual pos", "D144": "L3 Gantry deviation", "D146": "L3 Offset at start",
 "D300": "Sync start bits -> Cd.380", "D101": "L1 Data No. (1 go/2 back)",
 "D410": "L4 Axis2 ratio numerator 32bit", "D412": "L4 Axis2 ratio denominator 32bit",
 "D510": "L5 Cam position per cycle",
 "D608": "L6 Clutch status", "D610": "L6 Cam position per cycle", "D612": "L6 Glued product count",
 "X20": "Product sensor (L6)",
 "T0": "Stop pulse timer", "T5": "Cam1 write wait", "T6": "Cam2 write wait", "T10": "L1 Start wait",
 "T20": "L2 Start wait", "T60": "L6 Simulated sensor 4 s", "T61": "L6 Clutch command 0.2 s",
}
import re
def key(d):
    m = re.match(r"([A-Z]+)(\d+)", d); return m.group(1), int(m.group(2))
if __name__ == "__main__":
    groups = {}
    for d in C:
        t, n = key(d); groups.setdefault(t, []).append(n)
    for t, ns in groups.items():
        ns.sort()
        # split into blocks with gaps <= 20
        blocks, cur = [], [ns[0]]
        for n in ns[1:]:
            if n - cur[-1] <= 20: cur.append(n)
            else: blocks.append(cur); cur = [n]
        blocks.append(cur)
        for b in blocks:
            lines = [C.get(f"{t}{i}", "") for i in range(b[0], b[-1] + 1)]
            print(f"### {t}{b[0]}..{t}{b[-1]}")
            print("\n".join(lines))
